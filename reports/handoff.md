# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-10 — R5: preparazione del server Netcup (sotto-chat di M1). Ramo `claude/r5-server-preparazione`, da main 7c5b2700.

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #451 (https://github.com/Gasss23/Gas/pull/451). Tocca `scripts/` e `.github/` (macchina del bot): il bot dà neutral e il merge lo decide l'operatore.
2. R5, backup fuori dal server, **da decidere all'acquisto** (M1, 10-12). Raccomandazione: backup cifrato verso lo storage del fornitore o verso il Mac. Lo script per ora non lo fa.
3. R5, Claude sul server, **da decidere all'acquisto** (M1, 10-12). Raccomandazione: sì, perché con `GAS_SOLO_OPUS` acceso, senza Claude, Gas sul server si ferma. Le regole d'uso dell'abbonamento vanno riverificate prima (CLAUDE.md §2, roadmap R2 e capitolo 11).

PR letta con `gh api "repos/Gasss23/Gas/pulls?head=Gasss23:claude/r5-server-preparazione&base=main&state=open"` → `451	https://github.com/Gasss23/Gas/pull/451`. In questo ambiente `gh pr` non è disponibile: si usa solo REST.

---

## §1 SCOPE & ESITO FETTE

- **Fetta 1 — R5, preparazione del server Netcup**: `FATTA`
  - Script di installazione idempotente.
  - Servizi systemd: bot sempre acceso, giro notturno col timer, ripresa al boot, riavvio automatico, allarme se cade, «uomo morto».
  - Guida per l'operatore.
  - Test di sintassi e shellcheck, e la suite `tests/test_unit_server.py` in CI.
  - Nessuna chiave nel repo.
  - `scripts/server/` nel perimetro di review.

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md                        |   8 +++
 .claude/perimetro_review.txt                              |   2 +
 .github/workflows/ci.yml                                  |   8 +++
 reports/diff_sessione.md                                  |  24 ++++++---
 reports/guida_server_netcup.md                            | 207 +++++++++++++++
 reports/handoff.md                                        | n/d
 reports/roadmap.md                                        |   6 +--
 reports/stato_progetto.md                                 |  24 ++++++---
 reports/ultimo_report.md                                  |  64 +++++++++++++++--------
 scripts/server/allarme.sh                                 |  89 +++++++++++++++
 scripts/server/installa_server.sh                         | 276 +++++++++++++++
 scripts/server/systemd/gas-allarme@.service.in            |   9 ++++
 scripts/server/systemd/gas-controllo.service.in           |   9 ++++
 scripts/server/systemd/gas-controllo.timer.in             |  10 ++++
 scripts/server/systemd/gas-notte.service.in               |  16 ++++++
 scripts/server/systemd/gas-notte.timer.in                 |  10 ++++
 scripts/server/systemd/gas-sottofondo-riprendi.service.in |  19 +++++++
 scripts/server/systemd/gas-telegram.service.in            |  27 ++++++++++
 tests/test_unit_server.py                                 | 292 +++++++++++++++
```

NB:
- La riga di `reports/handoff.md` porta `n/d` e manca la riga di totale: regola «n/d» del §2, decisione dell'operatore del 2026-10-24.
- Le barre `+` delle righe con più di 50 modifiche sono accorciate; i numeri sono quelli reali.

## §3 GIT LOG --ONELINE (sessione)

```
88b94858 Merge di origin/main b7b7c169 (#461, #463) nel ramo della #451: stato di main con le decisioni R5, memoria unita, report del ramo (regola 3)
4e93d9ed docs(r5): fine task dopo il merge di main 5ff8b57e (review #949-R5-merge)
a3bc342b Merge di origin/main 5ff8b57e nel ramo della #451: report e stato uniti (decisioni R5 all'acquisto), memoria unita, report del ramo (regola 3)
9feac0dc docs(r5): fine task rifatto dopo cf6e9518 — verifica esterna #451 e stato CI
cf6e9518 docs(r5): note della verifica esterna #451 — prova del crollo e limiti dell'allarme
87febf2a docs(r5): fine task rifatto dopo ef521f09 — decisioni all'acquisto e stato CI
ef521f09 docs(r5): backup e Claude sul server «da decidere all'acquisto», con raccomandazione
b88ad124 docs(r5): report di fine task — preparazione del server Netcup
48e12a74 fix(r5): riserve della review #940 — /tmp del bot e cartelle sopra la copia di root
a9b474a8 chore(revisore): memoria review #941 — APPROVATO
0902c579 feat(r5): preparazione del server Netcup — installazione, servizi systemd, allarme
8052c1fb chore(revisore): memoria review #940 — APPROVATO CON RISERVE
71c26023 chore(revisore): memoria review #939 — BOCCIATO
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

I tre verdetti integrali del revisore, nell'ordine.
- Il #939-R5 e il #940-R5 riguardano il diff committato in 0902c579; le righe citate si riferiscono al diff di quei giri.
- Il #941-R5 riguarda il diff committato in 48e12a74.

### Review #939-R5 (primo giro)

## VERDETTO: BOCCIATO

Review #939-R5. Diff staged su `claude/r5-server-preparazione` sopra 7c5b2700: 15 file, +866/−5, sha256 del diff feb78290…, uguale prima e dopo la review. Letture obbligatorie fatte: CLAUDE.md §5/§8/§9/§10, stato_progetto (riga R5), memoria (lezioni launchd/systemd del 23 e 24 novembre).

Sull'indice esportato ho rilanciato `tests/test_unit_server.py`: 26 passed, 2 skipped (shellcheck non c'è in questo container; il test «senza root» salta perché giro da root). Sulle unità generate `systemd-analyze verify` dà solo «eseguibile mancante». Ho controllato il calendario 03:00 e che `%I` darebbe «gas/telegram.service»: quindi `%i` è la scelta giusta.

**Motivi bloccanti (2 MEDIA)**

- **R-939R5-1 MEDIA (bloccante): la ripresa al boot viene uccisa da systemd**
  - `scripts/server/systemd/gas-sottofondo-riprendi.service.in:8`: `Type=oneshot` senza `RemainAfterExit` e senza `KillMode`.
  - La catena è `riprendi_al_boot` → `controlla` → `avvia` (`modules/sottofondo/__init__.py:959`). `avvia` lancia `gas.py sottofondo <id>` staccato con `start_new_session=True` e ritorna subito.
  - `start_new_session` basta con launchd, ma il processo resta nel cgroup del servizio. Con systemd 252 (Debian 12) e 255 (Ubuntu 24.04), quando il processo principale di un oneshot finisce, il servizio si ferma e `KillMode=control-group` uccide tutto il cgroup, compreso il compito appena ripreso.
  - Effetto:
    - la «ripresa dei compiti al boot» promessa in `reports/guida_server_netcup.md:17` non funziona;
    - brucia una ripresa;
    - nel giornale scrive «Compito X ripreso»;
    - il compito riparte solo alla prima interazione.
  - Lo stesso succede ai compiti lanciati dal bot (`in_sottofondo` firmato) a ogni riavvio di `gas-telegram`: crollo, rilancio dello script per aggiornare (che riavvia sempre), riavvio notturno.
  - Correzione: nella riprendi mettere `RemainAfterExit=yes` (più `MemoryMax`), oppure `KillMode=process`. Per `gas-telegram` serve una scelta dichiarata (`KillMode=process`, oppure dire nella guida che un riavvio del bot interrompe i compiti in corso). Serve anche un test che controlli queste righe nell'unità.
- **R-939R5-2 MEDIA (bloccante): l'aggiornamento della guida apre a gas la strada verso root**
  - La procedura passa da `/tmp/server` (`reports/guida_server_netcup.md:167`, poi `sudo mv` + `chown -R` a `reports/guida_server_netcup.md:173`). Contraddice la promessa di `reports/guida_server_netcup.md:162` («Gas … non deve poter decidere cosa gira da root»).
  - Come si sfrutta:
    - i servizi di gas non hanno `PrivateTmp`, quindi gas vede la `/tmp` vera e può creare prima `/tmp/server` (sua, permessi 0777);
    - scp, che dal Mac usa SFTP, entra nella cartella già esistente e ci scrive dentro senza errori;
    - gas, padrone della cartella, sostituisce `installa_server.sh` o un modello `.in` (per esempio `User=root`) prima del `sudo mv`;
    - `chown -R` non cambia i permessi: lo 0777 resta, e con un descrittore aperto prima gas scrive anche dopo lo spostamento.
  - Risultato: root esegue codice di gas.
  - Correzione:
    - appoggiare i file nella casa di `amministratore` (es. `scp … amministratore@IP:server-nuovo`), poi `cp`, `chown -R root:root` e `chmod -R go-w`;
    - `PrivateTmp=true` sulle 5 unità di gas, come seconda barriera;
    - nello script, uno STOP se `$QUI` o `systemd/*.in` non sono di root o sono scrivibili da altri.
  - Il passo 7 della guida (`/tmp/gas_notte.yaml`, poi `install` da root nella casa di gas) va spostato allo stesso modo, e la copia va fatta con `sudo -u gas`.

**Elementi del diff esaminati**

- `scripts/server/installa_server.sh:66` — le unità si generano con sed dai modelli in `$QUI`, cioè la copia di root; i valori sono già controllati con regex (righe 51-59). Rischio: iniezione nei valori e modelli presi dal repo di gas. Esito: ok (lo diventa del tutto con la correzione di R-939R5-2).
- `scripts/server/installa_server.sh:152` — il drop-in con `PermitRootLogin no` e `AllowUsers` si scrive solo se l'amministratore ha una chiave; `sshd -t` passa prima del reload e, se fallisce, il file si toglie. Rischio: restare chiusi fuori. Esito: ok nel percorso della guida (passwd e prova da una seconda finestra, console Netcup al passo 0). Riserva bassa: nessun `sshd -T` che confermi la configurazione davvero attiva, e nel caso del solo socket attivo il reload può fermare lo script (meglio `try-reload-or-restart`).
- `scripts/server/installa_server.sh:205` — deploy key, known_hosts, git, venv, pip e chmod del `.env`, tutti fatti come gas. Rischio: root che segue un collegamento messo da gas, ed eseguibili di gas lanciati da root. Esito: ok. Il terminale è protetto dal `use_pty` predefinito di sudo su Debian 12 e Ubuntu 24.04.
- `scripts/server/installa_server.sh:249` — `grep` del `.env` fatto da root nella casa di gas. Rischio: un FIFO o un collegamento a `/dev/zero` blocca lo script o gli fa mangiare memoria. Esito: riserva bassa, farlo con `sudo -u gas`.
- `scripts/server/systemd/gas-telegram.service.in:6` — `StartLimit` sta correttamente in `[Unit]`, `OnFailure=gas-allarme@%n.service`. Rischio: allarmi e bot morto per sempre. Esito: riserva bassa.
  - Il commento dice «riavvii esauriti → allarme», ma con `RestartMode=normal` (il predefinito; solo `direct` salta `OnFailure`) l'allarme parte a ogni crollo.
  - Dopo 5 avvii falliti in 10 minuti il bot resta spento fino a un intervento a mano. Basta circa un minuto senza rete all'avvio: `getMe` fallisce (`modules/telegram/bot.py:561`) e `run_bot` restituisce 1. Va almeno scritto nella guida.
- `scripts/server/systemd/gas-notte.service.in:6` — `OnFailure` sul giro notturno. Rischio: falsi allarmi. Esito: riserva bassa. `gas.py notte` esce con 1 per un solo compito ko e con 2 per un giro già in corso (`modules/notte/notte.py:1102`), quindi arriva «il servizio è caduto» in notti normali. Valutare `SuccessExitStatus=2` e un testo diverso per la notte.
- `scripts/server/allarme.sh:77` — il token arriva a curl via `-K -` ed è controllato su `[A-Za-z0-9:_-]`, quindi niente iniezione nella config di curl; il `.env` non viene mai eseguito (test con trappola). Esito: ok. Cosmetica: il segno dell'ora si scrive prima dell'invio (`scripts/server/allarme.sh:53`), quindi un invio fallito rimanda il prossimo avviso di un'ora. In più gli id separati da «;» sono accettati qui ma non dal bot (`modules/telegram/bot.py:204` divide solo su «,»).
- `tests/test_unit_server.py:58` — controllo testuale «niente chown/chmod/install da root nella casa di gas». Rischio: un test che non prova quello che dichiara. Esito: ok, onesto sul suo perimetro (non copre `grep`, vedi riga 249). Quello che manca: nessun test su `KillMode`/`RemainAfterExit`, e quello sulle direttive non controlla in che sezione stanno.
- `scripts/server/installa_server.sh:111` — fail2ban con `backend = systemd`. Rischio: avvio fallito. Esito: riserva bassa, aggiungere `python3-systemd` alla riga 97. Con Recommends spenti fail2ban non parte e `set -e` ferma lo script al passo 2; è sicuro, perché succede prima di toccare SSH, ma blocca l'installazione.

**Idempotenza (punto 3):** ok passo per passo (utenti, chiave, swap, known_hosts, clone o pull, `.env`, unità). Cosmetica: le personalizzazioni passate via variabili non vengono ricordate; un `sudo bash …` senza le stesse variabili torna ai valori predefiniti. La guida usa solo i predefiniti, quindi oggi non pesa.

**Coerenza col progetto (punto 6):** va nella direzione di R5 e del cap. 8; Ollama è assente come deciso; il backup è dichiarato mancante; `scripts/server/` nel perimetro è coerente con la lezione del 24-11. Bassa: lo script non imposta il fuso orario. Il timer delle 03:00, il riavvio delle 04:30 e le ore «ingenue» di Gas (promemoria CRM, data nel system prompt) seguono il fuso del server; se l'immagine Netcup è in UTC, sono sfasati di 1-2 ore. Suggerito `timedatectl set-timezone Europe/Rome`, oppure un passo nella guida.

**Rischi esplicitamente esclusi:**
- Comportamento reale su una VPS Netcup non verificato: qui systemd non è il processo 1, quindi niente prova di avvio delle unità, di `OnFailure` né del `KillMode`. R-939R5-1 si basa sulla semantica documentata degli oneshot (`ExitType=main`, `KillMode=control-group`), non su un'esecuzione.
- shellcheck non rieseguito: manca nel container; mi fido del «pulito» dichiarato e della CI su ubuntu-latest.
- Modalità del filtro sshd di fail2ban (se le chiavi rifiutate contano come tentativi) non verificata.
- Fuso orario predefinito delle immagini Netcup non verificato.
- Conflitto con la PR #450 su `ci.yml` non controllato.

Memoria: riga `#939-R5` più 2 lezioni, committata da `scripts/commit_memoria_revisore.sh` (71c26023, solo `/home/user/Gas/.claude/agents/memoria_revisore.md`). Indice sotto review intatto (stesso sha256 feb78290…). Per il nuovo giro basta il delta su R-939R5-1 e R-939R5-2; le basse si possono chiudere insieme o tracciare in `/home/user/Gas/reports/stato_progetto.md`.

### Review #940-R5 (secondo giro)

## VERDETTO: APPROVATO CON RISERVE

Review #940-R5, secondo giro della #939-R5 su `claude/r5-server-preparazione` (sopra 7c5b2700). Diff staged: 15 file, +945/−5, sha256 d6740c24…, uguale prima e dopo questa review. I due motivi bloccanti del primo giro sono chiusi e provati. Restano due riserve BASSE e alcune cosmetiche. Il commit si può fare; le riserve vanno scritte in `reports/stato_progetto.md`.

**Come ho verificato**
- Ho riesportato l'indice e rilanciato `tests/test_unit_server.py`: 32 passed, 2 skipped. Uno è shellcheck, che qui non c'è; l'altro è «senza root», perché giro da root.
- Sulle unità generate, `systemd-analyze verify` segnala solo «eseguibile mancante».
- Ho provato `controlla_copia_root` dal vero, su una copia dello script fermata subito dopo il controllo:
  - copia pulita di root → passa;
  - modello scrivibile dal gruppo, cartella o+w, `systemd/` 1777, `systemd/` o script non di root, modello sostituito da un collegamento, nessun modello → tutti STOP.

**Elementi del diff esaminati**

1. `scripts/server/systemd/gas-sottofondo-riprendi.service.in:14` — `RemainAfterExit=yes` (con `MemoryMax`). Rischio: systemd uccide il compito appena ripreso. Esito: ok, **R-939R5-1 chiusa**. Finito il comando, il servizio resta «active (exited)» e il cgroup non si ferma più fino allo spegnimento. Il test lo verifica (`tests/test_unit_server.py:94`).

2. `scripts/server/installa_server.sh:59` — `controlla_copia_root`, chiamata da `scripts/server/installa_server.sh:100`, dopo il controllo di root e prima del passo 1. Rischio: root che esegue codice di gas. Esito: ok, **R-939R5-2 chiusa** insieme alla guida.
   - L'aggiornamento ora passa dalla casa di amministratore, con `cp`, `chown -R` e `chmod -R go-w` (`reports/guida_server_netcup.md:174`).
   - `stat` non segue i collegamenti, quindi un modello sostituito da un collegamento viene fermato.
   - Con `chmod go-w`, anche una cartella tenuta aperta da prima non dà più permesso di scrittura.
   - Il catalogo notturno si scrive con `sudo -u gas tee`.

3. `scripts/server/systemd/gas-telegram.service.in:21` — `KillMode=process` più `PrivateTmp=true`. Rischio: i compiti che «sopravvivono» al riavvio del bot. Esito: **riserva R-940R5-1**, sotto.

4. `scripts/server/allarme.sh:54` e `scripts/server/allarme.sh:85` — un segno per servizio, scritto solo dopo almeno un invio riuscito, uguale per i due modi. Rischio: troppi messaggi col bot che riparte ogni 30 secondi (`StartLimitIntervalSec=0`), e un invio fallito che fa saltare l'ora. Esito: ok, coperto dai test `tests/test_unit_server.py:270` e `tests/test_unit_server.py:279`. Gli id si separano solo con la virgola, come nel bot.

5. Correzioni piccole, tutte ok:
   - `scripts/server/installa_server.sh:259`: il `.env` lo legge gas, non più root.
   - `scripts/server/installa_server.sh:171`: `try-reload-or-restart` non fa nulla se il servizio ssh è spento, quindi niente stop dello script; `sshd -t` resta prima.
   - `scripts/server/installa_server.sh:107`: fuso orario validato con regex (niente «..») e controllato in `/usr/share/zoneinfo`.
   - `scripts/server/systemd/gas-notte.service.in:14`: `SuccessExitStatus=2`.
   - `python3-systemd` aggiunto ai pacchetti.

**Riserve**

- **R-940R5-1 BASSA (da provare sul server): un compito che sopravvive al riavvio del bot non può più usare `/tmp`**
  - Con `PrivateTmp=true`, quando un servizio si ferma systemd cancella la sua `/tmp` privata, per darne una nuova all'avvio successivo. Lo fa anche se i processi lasciati vivi da `KillMode=process` la usano ancora.
  - Dopo un riavvio del bot (crollo, aggiornamento), un compito sopravvissuto ha quindi una `/tmp` cancellata.
  - Ogni chiamata al cervello forte crea una cartella temporanea lì (`brains/claude_cli.py:584`). Fallisce, e il compito finisce in errore invece di riprendere come prima.
  - È il contrario della promessa di `reports/guida_server_netcup.md:184` e del commento dell'unità.
  - Inoltre il `claude -p` del turno in corso del bot sopravvive al riavvio e arriva in fondo alla sua richiesta.
  - Correzioni possibili:
    - (a) `Environment=TMPDIR=` su una cartella nella casa di gas, tenendo `PrivateTmp`;
    - (b) togliere `PrivateTmp` solo dal bot (R-939R5-2 resta chiusa dalla guida e da `controlla_copia_root`);
    - (c) tornare a `KillMode=control-group` e scrivere nella guida «si interrompono e riprendono al primo messaggio».
- **R-940R5-2 BASSA: `controlla_copia_root` non guarda le cartelle sopra `$QUI`**
  - Se la copia sta sotto una cartella in cui gas può scrivere, gas può scambiarla tra il controllo iniziale e il passo 12, cioè minuti dopo.
  - Col percorso della guida (`/root/server`, dentro `/root` con permessi 700) non succede.
  - Correzione: risolvere il percorso con `pwd -P` e controllare ogni cartella sopra (non scrivibile da altri, salvo quelle con sticky bit), oppure scrivere questo limite nella guida.
- **Cosmetiche:**
  - un `.env` sostituito da un FIFO blocca ancora il `grep` (ora fatto da gas, quindi solo un blocco dello script, non una scalata); basta un `[ -f ]` prima;
  - «riavvio notturno» in `reports/guida_server_netcup.md:184`: al riavvio del server i compiti vengono fermati e poi ripresi dall'unità di boot, non «continuano»;
  - una `~/server-nuovo` rimasta da un aggiornamento interrotto fa sì che scp metta la copia nuova dentro una sottocartella, e resta in uso lo script vecchio;
  - i valori personalizzati non vengono ricordati tra un giro e l'altro (già dichiarato).

**Rischi esplicitamente esclusi**
- Nessuna prova su una VPS vera, perché qui systemd non è il processo 1. R-940R5-1 si basa su come systemd gestisce la `/tmp` privata quando il servizio si ferma (la cancella e ne crea una nuova), non su un'esecuzione; va provata sul server: compito in corso, poi `systemctl restart gas-telegram`.
- `timedatectl set-timezone` ha bisogno di dbus: non ho verificato che ci sia sull'immagine Netcup. Se manca, lo script si ferma al passo 1, prima di toccare SSH, quindi senza danni.
- shellcheck non rieseguito (manca nel container): mi fido del «pulito» dichiarato e della CI.

Memoria: riga `#940-R5` più una lezione, committata da `scripts/commit_memoria_revisore.sh` (8052c1fb, solo `/home/user/Gas/.claude/agents/memoria_revisore.md`). Indice sotto review intatto (sha256 d6740c24…).

### Review #941-R5 (terzo giro)

## VERDETTO: APPROVATO

Review #941-R5, terzo giro. Diff staged sopra 0902c579: 5 file, +25/−6, sha256 7d41dc5b…, uguale prima e dopo la review. Le due riserve della #940-R5 sono chiuse e provate. Restano solo due note cosmetiche, nessuna da tracciare.

**Verifiche fatte**
- Ho riesportato l'indice e rilanciato `tests/test_unit_server.py`: 32 passed, 2 skipped. Uno è shellcheck, che qui manca; l'altro è «senza root», perché giro da root.
- Sulle unità generate, `systemd-analyze verify` segnala solo «eseguibile mancante».
- Ho provato `controlla_copia_root` dal vero, da root, su copie fermate subito dopo il controllo:

| Prova | Risultato |
|---|---|
| copia sotto la scratchpad in /tmp | STOP «/tmp è scrivibile da altri» |
| `/root/prova_r941/server` | OK |
| lanciata da un collegamento in /root | OK (`pwd -P` risolve il percorso vero) |
| cartella sopra con permessi 777 | STOP |
| cartella sopra non di root | STOP |
| lanciata con percorso relativo | OK |

**Elementi del diff esaminati**
1. `scripts/server/installa_server.sh:65`: il ciclo risale da `$QUI` fino a `/` e pretende che ogni cartella sia di root e non scrivibile da gruppo o altri. Insieme a `QUI` calcolato con `pwd -P`, toglie lo scambio della copia tra il controllo e il passo 12. Rischio esaminato: una cartella sopra scrivibile da gas, e /tmp con lo sticky bit. Esito: ok, **R-940R5-2 chiusa**. /tmp ora è rifiutata di proposito, e la guida lo dice (`reports/guida_server_netcup.md:184` e la riga successiva).
2. `scripts/server/systemd/gas-telegram.service.in:21`: tolto `PrivateTmp` solo dal bot, con un commento che spiega perché. Le altre 4 unità lo tengono. Il test controlla tutti e due i lati, compreso che il bot non ce l'abbia (`tests/test_unit_server.py:125`). Rischio esaminato: la /tmp privata cancellata sotto i compiti sopravvissuti, e la perdita della seconda barriera di R-939R5-2. Esito: ok, **R-940R5-1 chiusa**. La barriera principale contro la copia via /tmp ora la fanno la guida e il controllo delle cartelle sopra, che rifiuta /tmp anche se l'operatore esce dalla guida.
3. `scripts/server/installa_server.sh:256`: se il `.env` esiste ma non è un file normale (per esempio un FIFO), lo script si ferma prima del `grep`. Esito: ok. Il test sul collegamento resta prima.

**Note cosmetiche (non tracciate)**
- Un FIFO può ancora essere messo al posto del `.env` tra il controllo del passo 11 e il `grep` del passo 12. Il `grep` gira come gas, quindi il danno è solo uno script bloccato, che l'operatore vede.
- Con `KillMode=process`, anche il `claude -p` del turno in corso del bot sopravvive al riavvio e arriva in fondo alla sua richiesta.

**Rischi esplicitamente esclusi**
- Nessuna prova su una VPS vera, perché qui systemd non è il processo 1: il comportamento di `KillMode`, `RemainAfterExit` e `PrivateTmp` non l'ho provato eseguendo le unità.
- Le ACL (permessi estesi) sulle cartelle non le guarda `-perm /022`. Su /root e / sono insolite: non le ho verificate.
- shellcheck non rieseguito (manca nel container): mi fido del «pulito» dichiarato e della CI.

Memoria: riga `#941-R5`, nessuna lezione nuova. È committata da `scripts/commit_memoria_revisore.sh` (a9b474a8, solo `/home/user/Gas/.claude/agents/memoria_revisore.md`). Indice sotto review intatto (sha256 7d41dc5b…).

### Review #949-R5-merge (merge di origin/main 5ff8b57e nel ramo)

## VERDETTO: APPROVATO CON RISERVE

Review #949-R5-merge: merge in corso di origin/main 5ff8b57e in `claude/r5-server-preparazione` (PR #451, HEAD 9feac0dc, base 7c5b2700). Ho lavorato nel worktree `/tmp/claude-0/s/018909214455/scratchpad/wt451` e guardato solo la risoluzione dei conflitti. Lo sha256 del diff staged (5cc6d113…) è uguale prima e dopo la review.

**Elementi esaminati**

- **Controllo file per file a tre vie sui 50 file**, confrontando gli indici dei blob.
  - Quelli toccati solo da main sono identici a MERGE_HEAD.
  - Quelli solo del ramo sono identici a HEAD: tutto `scripts/server/` (es. `scripts/server/installa_server.sh:28`, `set -euo pipefail`), `tests/test_unit_server.py`, `.claude/perimetro_review.txt` e `reports/guida_server_netcup.md`.
  - I report di sessione sono identici a HEAD (regola 3).
  - Non ci sono voci non risolte né marcatori di conflitto.
- `.github/workflows/ci.yml:287` — il passo «Run server suite» del ramo. Rischio: perdere il runner fissato dalla #450, oppure uno dei due passi nuovi. Esito: **ok**.
  - Fusione senza conflitti: indice meno main = solo il passo del server; indice meno HEAD = solo le modifiche di main, cioè `runs-on: ubuntu-24.04` a `.github/workflows/ci.yml:36` e il passo del backup cifrato (riga 265).
  - Tutti e due i passi nuovi hanno `if: always()` e `pipefail`.
- `tests/test_unit_server.py:40` (`test_shellcheck`) e `tests/test_unit_server.py:156` (skip da root). Sull'indice esportato: 32 passed, 2 skipped. **Nota**: in questo ambiente manca shellcheck, quindi il dichiarato «33 passed, 1 skipped» vale solo dove shellcheck è installato. Il numero cambia, ma non c'entra col merge.
- Memoria e roadmap: unione esatta a multiinsieme, nello stesso ordine (indice meno main = righe del ramo, indice meno HEAD = righe di main).
- `reports/stato_progetto.md`: decisioni 8 e 9 di main poi 10 e 11 del ramo, numerate senza doppioni; prossimi passi 4 di main e 5 del ramo; #458 tolta dalle aperte; la riga R5 porta ora il numero #451. Corrisponde al dichiarato.
- Suite del kernel sull'indice esportato: 1304 PASS, 0 FAIL, uguale al dichiarato.

**Riserva**

- **R-949R5M-1 BASSA (report, ritardo ereditato da main).** Nello stato:
  - l'intestazione è ancora «Su main (905b1a2f)» (`reports/stato_progetto.md:8`) e la #458 (5ff8b57e) non compare fra le mergiate;
  - il prossimo passo 1 dice «Merge della #444» (`reports/stato_progetto.md:121`), ma la #444 è mergiata in 905b1a2f.

  Da sistemare a /fine-task. È la stessa voce di R-948R6M-1, perché i due rami partono dallo stesso stato di main.

**Coerenza col progetto**

Il merge non tocca il motore: `gas.py` e `modules/` sono identici a main. La CI resta su ubuntu-24.04 come vuole la #450 e include la suite del server. Il perimetro di review nuovo del ramo entra intatto.

**Rischio escluso**

Non ho verificato che shellcheck ci sia davvero sul runner ubuntu-24.04: in questo ambiente il test si salta, e se manca anche sul runner si salta anche lì, senza fallire. Non ho rieseguito le suite dei file solo di main (fa fede la CI di main). Non ho valutato il contenuto dei report di sessione del ramo.

**Memoria**

La riga #949-R5-merge è in `/tmp/claude-0/s/018909214455/scratchpad/wt451/.claude/agents/memoria_revisore.md` solo nel working tree del worktree (stato «MM»), NON committata e NON in staging. Aggiungila tu all'indice PRIMA di `scripts/segna_review_ok.sh`.

Gli output sono in `/tmp/claude-0/s/018909214455/scratchpad/m9_out.txt`.

### Review #952-R5-merge (merge di origin/main b7b7c169 nel ramo)

## VERDETTO: APPROVATO CON RISERVE

**#952-R5-merge**: PR #451, albero `/tmp/claude-0/s/018909214455/scratchpad/wt451`, ramo `claude/r5-server-preparazione`, HEAD 4e93d9ed, base 5ff8b57e. sha256 del diff staged 4bd5088e.

Metodo comune: controllo a tre vie confrontando gli indici dei blob. Per i file toccati da tutti e due i lati, il criterio decisivo è questo: indice meno main = esattamente il diff base→HEAD, e indice meno HEAD = esattamente il diff base→main, riga per riga nello stesso ordine.

**Elementi esaminati**
- `scripts/server/installa_server.sh:28`, `tests/test_unit_server.py:40` e `.github/workflows/ci.yml:287` (passo «Run server suite»). In questo giro main non tocca `scripts/server/`, `tests/test_unit_server.py` né `.github/`, quindi sono identici a HEAD. Esito: **ok**.
- I file solo di main sono identici a MERGE_HEAD; i report di sessione sono identici a HEAD. Roadmap e memoria sono l'unione esatta nell'ordine. Non ci sono voci non risolte né marcatori.
- Stato:
  - decisioni: la 9 di main, poi 10 e 11 della R5, senza doppioni;
  - prossimi passi: quelli di main più il 5 della R5;
  - la #463 è tolta dalle aperte.
- Suite del server sull'indice esportato: 32 passed, 2 skipped. In questo ambiente manca shellcheck, e lo skip «da root» scatta sempre. «33 passed» vale solo con shellcheck installato.

**Riserve**
- R-952R5M-1 BASSA (report): in «PR aperte» la #451 compare **due volte**: la riga corta di main e il blocco lungo del ramo, con riserve e prove del primo giorno. Va tenuta una sola voce; consiglio il blocco lungo con il numero.
- R-952R5M-2 BASSA (ereditata da main): l'intestazione dice ancora «Su main (0dbb9bc1)» e la #463 non è fra le mergiate.

**Rischio escluso**: non ho rifatto il kernel, perché il codice è identico a main. Non ho verificato che shellcheck sia presente sul runner della CI.

## §5 DELTA TEST DEL MOTORE

Dopo il merge di main b7b7c169: suite del server `33 passed, 1 skipped in 2.33s` (con shellcheck sul PATH); il kernel non cambia perché il codice è quello di main.

- `gas.py` non è stato toccato e nemmeno `tests/test_unit_kernel.py`, quindi la suite del kernel è invariata. Qui non l'ho lanciata: la lancia la CI.
- Nuova suite `tests/test_unit_server.py`, da 0 a 34 test. Esito reale qui, con shellcheck 0.11 sul PATH:

```
33 passed, 1 skipped in 1.03s
```

Dopo il merge di main 5ff8b57e, sull'indice del merge: kernel `=== RIEPILOGO: 1304 PASS, 0 FAIL ===` e server `33 passed, 1 skipped in 2.02s` (con shellcheck sul PATH).

Lo skip è `test_senza_root_si_ferma`: salta da root, perché lo script partirebbe davvero. Sul runner della CI, che non è root, gira.

## §6 STATO CI

Output reale (`gh api repos/Gasss23/Gas/actions/runs?branch=claude/r5-server-preparazione`) alla scrittura dell'handoff, dopo il riallineamento a main b7b7c169:

```
48623326540	verifica-bot	pull_request_target	4e93d9ed	completed	success
48623316732	CI	push	4e93d9ed	completed	success
48496020094	verifica-bot	pull_request_target	9feac0dc	completed	success
```

Mappatura commit → run:
- 88b94858 (merge di main b7b7c169) e il commit di fine task: pushati insieme, quindi run non ancora disponibile alla scrittura dell'handoff.
- I commit precedenti: le run sono quelle elencate sopra e nei giri prima; i commit pushati insieme non hanno una run sul loro SHA.

## §7 RISERVE APERTE

- Riserve del merge con main b7b7c169 (stato in ritardo su main, doppione della #451): chiuse in questo fine task.

- R-949R5M-1 BASSA (stato in ritardo rispetto a main): chiusa in questo fine task.
- Riserve dei verdetti: R-939R5-1 e R-939R5-2 (MEDIA) sono chiuse dalla #940. R-940R5-1 e R-940R5-2 (BASSE) sono chiuse dalla #941. Nessuna riserva aperta.
- Cosmetiche, registrate in `reports/stato_progetto.md`:
  - `~/server-nuovo` rimasta da un aggiornamento interrotto;
  - i valori personalizzati non vengono ricordati tra un giro e l'altro;
  - `timedatectl` va provato sull'immagine Netcup.
- Verifica esterna #451 (https://github.com/Gasss23/Gas/pull/451#issuecomment-7578633509): APPROVATO CON RISERVE, nessuna ALTA o MEDIA. Le BASSE sono portate nella guida e nello stato (cf6e9518):
  - V-1: `OnFailure` con `Restart=always` è da provare (prova del crollo nella guida);
  - V-2: possibile falso allarme dell'«uomo morto» durante un riavvio;
  - V-3: i due allarmi condividono il limite di uno all'ora.
- Da provare sul server vero, primo giorno: `KillMode=process`, `RemainAfterExit` e `PrivateTmp` (restart del bot con un compito in corso; riavvio del server).

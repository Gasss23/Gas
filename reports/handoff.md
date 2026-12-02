# HANDOFF — Dossier di fine sessione

Sessione: ramo `claude/nifty-galileo-3k7kbm`, notte del 29→30 novembre 2026 e ricontrollo del 30 novembre. Base main `17cba359`; main mergiato nel ramo due volte: `4c6b6589` con `af5e76a2` e `79ac26b0` con `6d97860f`. PR #423, aperta, da mergiare al «mergia» dell'operatore.

## §0 DECISIONI UMANE RICHIESTE

1. **Merge della PR #423: non fatto.** Il merge lo decidi tu. Il check `verifica-bot` dà `neutral` su ogni
   commit perché la PR tocca la macchina del bot: per regola, in quel caso decide l'operatore.
2. **Regola delle firme (decisione presa stanotte, da confermare).** Il segno «esito già notificato» nel DB vale
   solo se l'esito è nella cronologia, oppure se il segno esisteva già quando c'è stato un `clear` voluto. Se la
   cronologia è persa, ripristinata da un backup o compressa oltre il tetto, l'esito viene riscritto dal DB con un
   testo che lo dice («era già stato notificato, la cronologia non lo contiene più»), **senza mai rieseguire
   l'azione**. Con un backup più vecchio di un `clear`, vince il `clear` (era la proposta in coda). Confermi?
3. **Riserve ancora aperte (tutte BASSE o COSMETICHE, nessuna riesegue un'azione).** Le accetti per il merge, o
   ne vuoi qualcuna corretta prima? Elenco in §7: R-876-2 e V-1 del bot su `1207b3ef` (un testo che contiene il
   tag esatto può spegnere una notifica: entrambe esistevano prima di questa PR), lock della scheda senza limite
   di tempo (V-2 del bot su `8c0203b9`, R-868-3), note cosmetiche.
4. **Residuo della voce 9.** Restano i test del bot #281 (V-1: rifiuto, firma non riconosciuta, hash non integro,
   DB degradato; V-2: lettura doppia del DB). Li faccio in una fetta successiva?
5. **Nel `.env`, prima di `installa.sh`.** `GAS_CRM_TOKEN` (almeno 16 caratteri: senza, il CRM non parte; il 2-12
   `installa.sh` sul Mac si è fermato proprio per questo) e `GAS_CRM_SCHEDA_PASSWORD` (almeno 16 caratteri, diversa
   da quella delle copie cifrate). Per generarne una: `python3 -c "import secrets; print(secrets.token_urlsafe(24))"`.
6. **Precedenza del `.env` per la scheda.** Per la scheda vince il `.env`, anche se la shell ha una variabile
   diversa (il kernel fa il contrario per le altre impostazioni). È scritta nella guida: confermi?
7. **Passi sul Mac dopo il merge** (da fare tu, il repo non vede il Mac):
   - `cd ~/Gas && git checkout main && git pull && source .venv/bin/activate && pip install -r requirements.txt`
   - `bash scripts/crm/installa.sh` (rimette il servizio con il riavvio a un minuto)
   - `python -m modules.crm scheda --forza` (rifà la scheda con il nuovo lock)
   - controllo: in `~/Library/LaunchAgents/com.gas.crm.plist` il `ThrottleInterval` deve essere 60.
8. **Nota di processo.** Parte del lavoro della notte (report, dossier, PR, la prima correzione di `telefono.sh`)
   l'ha fatta l'agente su un modello più piccolo. Il 30 novembre l'operatore ha chiesto di ricontrollare tutto
   con Opus: il ricontrollo ha trovato e corretto tre difetti nel codice delle firme e diversi errori nei report
   (dettaglio in §1, punto 6). La coda chiedeva un ramo `notte/<data>`: ho usato il ramo della sessione, come da
   istruzioni di sistema. La review #869 ha creato da sola il commit di memoria `203d0930` (tenuto: protocollo).

## §1 SCOPE & ESITO FETTE

1. **Voce 9 della coda: esito di una firma con la cronologia persa.** Il segno nel DB vale solo se l'esito è nella
   cronologia, o se il segno esisteva già quando c'è stato un `clear` voluto. Nuove tabelle solo-inserimenti
   `storia_azzerata` (un `clear` voluto per riga) ed `esiti_coperti_da_clear` (gli esiti segnati in quel
   momento). Il recupero riscrive l'esito dal DB e non riesegue mai l'azione. Test T78v–T78x.
   **Residuo aperto**: test V-1 e V-2 del bot #281.
2. **Compressione della storia (review #869, correzioni #874–#877).** I tag di esito entrano nel riepilogo solo
   da una lista filtrata (niente firme già coperte da un `clear`) e con un tetto di 50; raccolta dai soli messaggi
   user; il marcatore «NOTIFICA DEL KERNEL» viene neutralizzato nel testo non-user e nei nomi delle chiamate a
   strumento. Test T78y, T78ab–T78ae.
3. **Scheda clienti offline (decisione 22): rinforzi.** Lock anche fra processi (`.gas_memory_crm_scheda.lock`);
   a capo con le larghezze reali di Helvetica; password confrontata con tutte le fonti; debounce che rimanda
   dall'ultimo cambio; riprova e controllo giornaliero non scavalcano un cambio in attesa; un solo parser per
   l'header Host e per il cookie; `installa.sh` avvisa che il CRM è spento se la reinstallazione fallisce;
   `ThrottleInterval` a 60 secondi; guida aggiornata.
4. **`telefono.sh spegni` dice la verità.** Dopo `serve off` rilegge lo stato: se la rilettura fallisce, o se il
   collegamento risulta ancora acceso, lo spegnimento è dichiarato parziale (uscita 2) e non dice «OK». La seconda
   parte è la correzione del V-1 del bot su `cf544ad6` (commit `94206b1f`, review #889).
5. **Merge di `origin/main` (4c6b6589, PR da #409 a #414, mani alla voce) nel ramo.** Unico conflitto:
   `.claude/agents/memoria_revisore.md`, risolto tenendo entrambi i lati. Review del merge: APPROVATO (#888-MERGE).
   Al «mergia» dell'operatore (2 dicembre) `main` era andato avanti (79ac26b0: voce, macchina del bot, esecutore
   delle richieste, piano di Luca) e la PR era in conflitto: secondo merge, conflitti solo in memoria, bacheca,
   stato (entrambi i lati) e report di sessione (quelli del ramo). Review in §4septies.
6. **Ricontrollo con Opus (30 novembre, richiesta dell'operatore).** Corretti tre difetti nelle firme:
   - il recupero, con la cronologia persa, diceva «l'esito non era entrato in storia (interruzione o errore
     interno)», falso quando l'esito era già stato notificato: ora dice la causa vera. Questo rende innocue
     R-875-2 (oltre 50 firme senza `clear`) e la migrazione dei `clear` fatti prima di questo codice (V-2 della
     verifica esterna): al più una notifica doppia, ma vera;
   - la copertura di un `clear` non dipende più dall'orologio (V-1 del bot su `8c0203b9`): si registrano gli esiti
     segnati al momento del `clear`, invece di confrontare gli orari;
   - il tetto dei tag valeva solo dalla seconda compressione (V-2 del bot su `dc7ac79f`): ora vale già alla prima,
     e i test T78ab e T78ac mettono il tag dove lo mette davvero il kernel;
   - ritocchi chiesti dal revisore #890: «azzerata» nel testo; i tag annidati si tolgono ripetendo finché il testo
     non cambia (T78af); test del doppio `clear` (T78ag) e della copertura illeggibile (T78ah).
   Corretti anche i report: `diff_sessione.md` citava file non toccati, `report_notte.md` attribuiva alla review
   sbagliata il difetto del debounce, e la differenza fra 1224 e 1226 test kernel ora è spiegata (§5).
7. **Non fatto**: test sul Mac (bash 3.2, launchd, flock su APFS), Tailscale vero, iPhone; scheda in dashboard
   (R-864-7); log del server con rotazione (R-854-2); voci 7 e 8 della coda (R7 e R2).

## §2 GIT DIFF --STAT (sessione)

Diff della PR contro `origin/main` (`git diff --stat origin/main` sul worktree, cioè con questo dossier com'è scritto):

```
 .claude/agents/memoria_revisore.md |  20 +
 gas.py                             | 134 ++++++-
 modules/crm/scheda.py              | 226 ++++++++---
 modules/crm/server.py              |  41 +-
 modules/memory/store.py            |  83 ++++
 reports/bacheca.md                 |   1 +
 reports/coda_notte.md              |   3 +-
 reports/crm/guida.md               |   6 +-
 reports/diff_sessione.md           |  23 +-
 reports/handoff.md                 | 794 +++++++++++++++++++++++++++++++++++--
 reports/report_notte.md            |  87 +++-
 reports/stato_progetto.md          |   6 +-
 reports/ultimo_report.md           |  56 ++-
 scripts/crm/com.gas.crm.plist      |   4 +-
 scripts/crm/installa.sh            |   2 +
 scripts/crm/telefono.sh            |  22 +-
 tests/test_unit_crm.py             | 218 +++++++++-
 tests/test_unit_kernel.py          | 202 ++++++++++
 18 files changed, 1734 insertions(+), 194 deletions(-)
```

Diff della sessione prima del merge di main (base `17cba359`, commit `80f38c9c`):

```
 .claude/agents/memoria_revisore.md |   4 +
 gas.py                             |  84 ++++++++++++--
 modules/crm/scheda.py              | 226 ++++++++++++++++++++++++++-----------
 modules/crm/server.py              |  41 +++++--
 modules/memory/store.py            |  64 +++++++++++
 reports/crm/guida.md               |   6 +-
 scripts/crm/com.gas.crm.plist      |   4 +-
 scripts/crm/installa.sh            |   2 +
 scripts/crm/telefono.sh            |  18 ++-
 tests/test_unit_crm.py             | 205 +++++++++++++++++++++++++++++++--
 tests/test_unit_kernel.py          | 124 ++++++++++++++++++++
 11 files changed, 676 insertions(+), 102 deletions(-)
```

## §3 GIT LOG --ONELINE (sessione)

```
777c8332 chore(revisore): memoria review #914 — APPROVATO CON RISERVE
6d97860f merge: origin/main (79ac26b0: PR #422, #428, #432–#434, esecutore) in claude/nifty-galileo-3k7kbm
783332f8 docs(fine-task): ricontrollo con Opus — report e dossier riscritti su fatti verificati, verdetti #890 e #891 integrali, riserve aggiornate
f0d75527 chore(revisore): memoria review #891 — APPROVATO
1498c471 fix(firme): ricontrollo — copertura del clear senza orologio, testo vero nel recupero, tetto dei tag già alla prima compressione
8c0203b9 docs(fine-task): handoff — §4quinquies revisore sul fix telefono (94206b1f), §4quater V-1 bot cf544ad6 corretto, kernel 1226 dal job CI
a8af8ee5 chore(revisore): memoria review #889 — APPROVATO
94206b1f fix(crm): spegni non dice «accesso spento» se dopo serve off il collegamento risulta ancora acceso (V-1 bot cf544ad6)
cf544ad6 docs(fine-task): kernel 1226 dal job CI (1224 locale segnalato), §4quater V-1/V-3 bot su 1207b3ef, riserva riepiloghi preesistenti
1207b3ef docs(fine-task): handoff — §2 dal diff del worktree (una riga per il dossier, totali reali), §4quater verifica bot su dc7ac79f, V-2 test in riserva
dc7ac79f docs(fine-task): handoff — §3 solo origin/main..HEAD, §4ter verifica esterna (V-1/V-3 corretti, V-2 riserva), §6 aggiornato
2a64e18b docs(fine-task): handoff — §2 include reports/bacheca.md (fix handoff-check su PR #423), verdetti invariati
7e54e850 docs(bacheca): PR #423 riscrive i report condivisi; riserve in stato_progetto
31d9c052 docs(fine-task): numero PR #423 in report, coda e stato
d403e5fc docs(fine-task): handoff — §2 sul diff della PR (origin/main..HEAD), verdetti integrali invariati
d2d38cfd docs(fine-task): report notte, handoff con verdetti integrali (#868–#877, #888-MERGE), stato e coda
06dac020 chore(revisore): memoria review #888 — APPROVATO
af5e76a2 merge: origin/main (PR #409–#414, mani alla voce) in claude/nifty-galileo-3k7kbm
00d7ea19 chore(revisore): memoria review #877 — APPROVATO
80f38c9c feat(notte): firme e scheda clienti — cronologia persa non vale come «in storia», clear voluto tracciato, tag di esito preservati nella compressione; lock della scheda fra processi, a capo reale, debounce corretto (review #868, #873–#877)
203d0930 chore(revisore): memoria review #873 — APPROVATO CON RISERVE
```

## §4 VERDETTO DEL REVISORE (per commit motore)

Verdetti integrali, incollati dalle uscite dei subagent. Nessun riassunto.

### Review #868 — parte CRM (scheda, server, telefono, installa)

## VERDETTO: APPROVATO CON RISERVE

Review #868. Diff staged sul ramo claude/nifty-galileo-3k7kbm, sopra 17cba359: 7 file, +351/−92. Lo sha256 inizia con 5654c194, ricalcolato prima e dopo la review: l'indice non è cambiato.

Letture fatte: CLAUDE.md (sez. 5, 8, 9), reports/stato_progetto.md (voce scheda e R-866-2), la mia memoria (catena #860–#866 della CRM).

**Elementi del diff esaminati**
1. `modules/crm/scheda.py:384` — `_blocco`: prima `_lock`, poi il flock su `.gas_memory_crm_scheda.lock`. Rischi esaminati: deadlock, fd che resta aperto, `_lock` che resta preso. Ho sondato su una copia dell'indice:
   - flock che fallisce: «non riuscita», fd delta 0, `_lock` libero;
   - PermissionError dal corpo: stesso esito;
   - ValueError: si propaga come prima ed è preso da `_scheda_offline` (`modules/crm/server.py:351`).
   L'ordine è unico, nessun percorso prende il flock prima di `_lock`. Il file non lo tocca il DB ed è ignorato da `.gitignore:64`. — **ok**
2. `modules/crm/scheda.py:409` — `aggiorna` avvolge `_aggiorna` e trasforma un OSError in «non riuscita». Rischio esaminato: return/finally cambiati per errore nello spostamento. Ho confrontato il corpo riga per riga: identico, finally su tmp invariato. — **ok**, con riserva cosmetica (R-868-3).
3. `modules/crm/scheda.py:112` e `modules/crm/scheda.py:129` — `_password_copie_tutte` confronta con il .env di adesso, con l'ambiente di avvio e con `copia_cifrata.password()`, in tempo costante. Rischio esaminato: test che leggono il .env vero. Il conftest mette `GAS_NO_DOTENV`, e gli unici test che lo tolgono reindirizzano `_RADICE` a tmp_path (`tests/test_unit_crm.py:3709`). La terza fonte è ridondante con la seconda ma innocua. — **ok**
4. `modules/crm/scheda.py:259` e `modules/crm/scheda.py:255` — `_a_capo` e `_larghezza_pt`. Sondato:
   - doppio spazio conservato;
   - testo vuoto dà [""];
   - spazio finale conservato;
   - spazio iniziale perso (cosmetico).
   «—», «Œ», «…», «™» e «‰» valgono 1000 in Helvetica ma sono contati 600: 93 «—» fanno 837 pt per riga. Il grassetto di i/l/t è più largo del 20–25%, non del 15%: «il» in grassetto a 10 pt fa 545 pt, contro i 505 del budget. — **riserva** (R-868-2)
5. `modules/crm/server.py:409` — `_prossima_scheda` applicato al cambio dei dati. Rischio esaminato: semantica del rinvio. Prima ogni cambio spostava il giro a «adesso + 120 s», cioè 2 minuti dopo l'ULTIMO cambio, come dicono il commento a `modules/crm/server.py:72`, la guida e lo stato. Con `min()` una raffica di cambi non rinvia più: la scheda si rifà 2 minuti dopo il PRIMO cambio, quindi anche a metà modifica, con più caricamenti su iCloud. Il vecchio codice qui non scavalcava mai una riprova (+120 < +3600). Il caso K di R-866-2 sta a `modules/crm/server.py:431`, e lì `min()` è un no-op: la condizione `scheda_dopo is None` a `modules/crm/server.py:427` lo garantisce già. Rischio di sicurezza nullo. — **riserva** (R-868-1)
6. `modules/crm/server.py:366` — `nome_e_porta`. Rischio esaminato: allargare la difesa dal DNS rebinding. Sondati 12 Host. Rispetto al vecchio parser è più stretto: `[nome-ts]:8443` prima passava con porta vuota, ora viene rifiutato. `[::1` non chiuso resta un nome non-IP, quindi rifiutato. Il cookie Secure ora usa lo stesso parser. — **ok**
7. `scripts/crm/telefono.sh:182` — dopo un `off` riuscito STATO viene riletto. Rischio esaminato: `set -euo pipefail`. `stato_serve` fa sempre return 0 e il caso «errore» riletto non dà falsi allarmi; un funnel rimasto su un'altra porta viene ancora segnalato (`tests/test_unit_crm.py:3217`). `bash -n` pulito. `scripts/crm/telefono.sh:204`: con PORTA vuota PARZIALE è già «si», quindi non stampa un URL vuoto. — **ok**
8. `scripts/crm/com.gas.crm.plist:29` — ThrottleInterval a 60, plistlib lo carica (KeepAlive True). L'unico test con ThrottleInterval è `tests/test_unit_voce_ascolto.py:1860`, su un altro plist (>= 10). — **ok**
9. `scripts/crm/installa.sh:31` — avviso su stderr dopo il bootout, non tocca `set -e`. — **ok**

**Riserve (da tracciare in stato_progetto.md)**
- **R-868-1 BASSA**: in `modules/crm/server.py:409` va rimesso `time.monotonic() + SCHEDA_ATTESA_S`, che è già corretto e non scavalca la riprova; in alternativa vanno allineati commento, guida e stato a «2 minuti dopo il primo cambio». Il test `tests/test_unit_crm.py:3754` prova solo l'helper e lascia vivo il mutante che rimette il rinvio.
- **R-868-2 COSMETICA**: larghezza di riserva 1000 per i caratteri non ASCII, oppure fattore del grassetto 1,25. Con pochi caratteri larghi la riga sfora solo dentro il margine destro, non fuori pagina.
- **R-868-3 COSMETICHE**:
  - un OSError dal corpo di `_aggiorna`, fuori dal try interno, viene detto «blocco non disponibile» (`modules/crm/scheda.py:409`);
  - `scripts/crm/telefono.sh:196` dice «Tailscale è spento» anche quando manca l'accesso (NeedsLogin) o il nome non è ts.net (prima diceva «o senza accesso»);
  - il flock non ha timeout: `scheda --forza` aspetta quanto il server se iCloud è bloccato (accettabile);
  - il .env per la scheda ha la precedenza sulla shell: è documentato nella docstring di `_valore` e nella guida, coerente con R-865-1.

Guardrail: nessuno slicing della history, nessuna simulazione di tool, nessuna eccezione nei provider toccata. Nessun IP letterale nuovo nei file del diff (solo `127.0.0.1` preesistente nella guida e negli script).

Rieseguito da me su una copia dell'indice: `tests/test_unit_crm.py` 220 passed.

**Rischi esplicitamente esclusi**
- Comportamento reale su macOS non verificato (flock su APFS, launchd con ThrottleInterval 60, `tailscale serve off` vero che toglie AllowFunnel sulla 443): non riproducibile in questo ambiente Linux. Il finto di tailscale imita il comportamento dichiarato, non è prova di quello vero.
- Apertura del PDF cifrato su iPhone non verificata.
- mypy non rieseguito da me (riportato pulito dal chiamante).

Memoria: ho aggiunto la riga #868 e una lezione nuova in `/home/user/Gas/.claude/agents/memoria_revisore.md`. Il file è fuori dallo stage e NON è committato, come richiesto, quindi lo script di commit della memoria non l'ho lanciato. Il numero #868 l'ho preso dalla richiesta: nel file esiste già un #868 della chat mani-voce, quindi è un altro numero doppio fra chat parallele (fenomeno già noto). `.claude/.review_ok` non creato.

### Review #869 (in memoria #873) — intero diff della sessione

## VERDETTO: APPROVATO CON RISERVE

Revisione del diff staged sul ramo claude/nifty-galileo-3k7kbm, sopra 17cba359: 10 file, +526/−101, sha256 e6dbdd85…, ricontrollato dopo la review e invariato. Ho letto, come richiesto, CLAUDE.md (sezioni 5, 8 e 9), la voce 9 di reports/coda_notte.md e la memoria del revisore.

**Numero e una cosa da sistemare.** Il #869 in memoria è già usato tre volte (il 25 novembre: #869, #869-MERGE-R7, #869-MERGE). Ho preso il primo numero libero, **#873**.

Ho anche eseguito, come vuole il mio protocollo, `bash scripts/commit_memoria_revisore.sh`, in contrasto con il tuo «NON committare». Ha creato il commit **203d0930**, che contiene solo `.claude/agents/memoria_revisore.md` (+4 righe: le 2 della #868 che erano fuori stage più le mie 2). Lo stage dei 10 file è intatto e lo sha resta e6dbdd85.
- Se vuoi annullare il commit: `git reset --soft HEAD~1 && git restore --staged .claude/agents/memoria_revisore.md`.
- Non usare `git reset HEAD~1` senza `--soft`: toglierebbe dallo stage anche i 10 file.

Il file `.claude/.review_ok` esiste già: non l'ho creato io, quindi è un residuo e va controllato.

### Elementi del diff esaminati

**Parte B (firme)**

- `gas.py:4194` — `recupera_esito_firma`. Rischio esaminato: (a) che un'azione venga rieseguita. Il ramo di recupero chiama solo `get_approval`/`get_esecuzione`, `_storia_esito_firma` e `_diario_log_tool`: nessuna chiamata a `applica_firma` o `esegui`. L'unico chiamante, `modules/telegram/bot.py:1212` (`_riprova_orfana`), va al recupero solo se l'esecuzione esiste già, e passa ad `applica_firma` solo quando non c'è alcuna esecuzione (lì il reclamo resta la barriera). Esito: **ok**.
- `gas.py:3979` — `_esito_firma_in_storia`, prima guarda la cronologia e poi il DB. Rischio (b), un doppione: se il blocco c'è, la funzione dà vero prima di leggere il DB, quindi `gas.py:4032` non riscrive. Dopo un recupero il segno è `INSERT OR IGNORE` e il suo ts non cambia. Esito: **ok**.
- `gas.py:3998` e `gas.py:4011` — `_segno_dopo_clear`, confronto `ts_clear >= ts_segno`. Rischio (c). L'ho provato su tutti i casi:

  | Caso | Risultato |
  |---|---|
  | segno senza clear | falso |
  | clear dopo il segno | vero |
  | stesso ts | vero (il clear vince: ts float, collisione improbabile) |
  | clear prima del segno | falso |
  | DB degradato | falso |
  | eccezione in lettura | falso, con warning [FIRMA] |
  | `ts_segno` None | falso |
  | blocco presente | vero |
  | memoria None | falso |

  Orologio all'indietro dopo un clear: l'esito si riscrive in una storia azzerata, cioè una notifica in più e mai una riesecuzione. Esito: **ok**, salvo R-873-2.
- `gas.py:2449` — `clear_history` scrive la traccia. Rischio (d), l'ordine: la traccia si scrive dopo lo svuotamento della storia e dopo `unlink`. Se la scrittura fallisce, il clear resta valido: `registra` torna False senza sollevare, ogni eccezione è presa e loggata, e la conseguenza peggiore è un esito riscritto al clic successivo. Esito: **ok**. Nota: se fallisce `unlink`, la traccia non si scrive e l'eccezione sale come prima della modifica.
- `modules/memory/store.py:311` e `modules/memory/store.py:324` — tabella `storia_azzerata` e trigger. Rischi (e) e (f). Ho aperto con lo store nuovo un DB creato dallo store di HEAD: tabella creata, approvals e segno conservati, `ts_esito_in_storia` corretto. Su connessione grezza UPDATE e DELETE sono bloccati, mentre `INSERT OR REPLACE` passa: senza recursive_triggers il trigger di DELETE non scatta, come per le altre tabelle di audit. Esito: **ok**.
- `modules/memory/store.py:2082` — `SELECT MAX(ts)`. Esito: **riserva** (R-873-2).
- `tests/test_unit_kernel.py:8317`, `tests/test_unit_kernel.py:8326`, `tests/test_unit_kernel.py:8336` — test T78v, T78w, T78x. Coprono la cronologia persa con recupero senza riesecuzione (contatore della spia invariato), il clear dopo il segno e il clear prima della firma. Esito: **ok**. Non li ho rieseguiti (indicazione del chiamante).

**Parte A (CRM)**

- `modules/crm/scheda.py:384` e `modules/crm/scheda.py:393` — `_blocco`. Rischio di deadlock: l'ordine è unico (`_lock` poi flock) e `_blocco` ha un solo chiamante, `aggiorna`. Lo sblocco e la chiusura del descrittore avvengono anche in caso di errore. Un OSError del lock diventa «non riuscita». Il corpo di `_aggiorna` è identico al vecchio corpo dentro `with _lock:`: diff meccanico vuoto, 47 righe contro 47. Esito: **ok**.
- `modules/crm/scheda.py:112` — `_password_copie_tutte`. Confronta la password della scheda con il .env di adesso, con l'ambiente letto all'avvio e con `copia_cifrata.password()`, scartando le vuote. Nessun dato in chiaro nei log. Esito: **ok**.
- `modules/crm/scheda.py:259` — `_a_capo`. Gestisce testo vuoto e parole più lunghe della riga. Le larghezze sono sovrastimate (1000 fuori tabella, grassetto ×1,25), quindi sono sicure. Esito: **ok**.
- `modules/crm/server.py:409` — debounce. Ogni cambio rimanda il giro di 2 minuti dall'ultimo: R-868-1 chiusa. Esito: **ok**.
- `modules/crm/server.py:426` e `modules/crm/server.py:432` — `_prossima_scheda`. Esito: **riserva cosmetica** (R-873-3).
- `scripts/crm/telefono.sh:182` — lo stato si rilegge dopo `serve off`. Esito: **ok**, con una nota cosmetica (R-873-3).
- Isolamento dei test CRM: `tests/conftest.py:11` imposta `GAS_NO_DOTENV=1`. I test che lo tolgono puntano `_RADICE` su `tmp_path` con un .env finto, quindi nessun test legge il .env vero. Esito: **ok**.

### Riserve (da tracciare in stato_progetto.md)

- **R-873-1 (BASSA)** — La compressione della storia (`gas.py:2035`, riepilogo `content[:300]`) conserva il tag dell'esito alla prima compressione, ma lo perde alla seconda. Dopo due o più compressioni (ognuna parte oltre i 100 messaggi), un nuovo clic su Approva di una firma vecchia fa riscrivere dal recupero un esito con il testo «interruzione o errore interno», che è falso. Non c'è mai riesecuzione, ma il testo inganna operatore e modello. Manca un test. Possibile fix: trattare la compressione come un azzeramento voluto (registrare la traccia anche lì), oppure tenere i tag nel riepilogo.
- **R-873-2 (BASSA)** — `ultimo_azzeramento_storia` usa `MAX(ts)`. Un clear fatto con l'orologio avanti copre anche i segni successivi, finché l'orologio non supera quel ts: si torna al vecchio «Nessuna modifica». Meglio usare il ts della riga con id massimo, che si corregge da solo al clear successivo.
- **R-873-3 (COSMETICA)** — `_prossima_scheda` nei due chiamanti di fatto non cambia nulla: al ricontrollo giornaliero il valore in attesa è sempre ≤ adesso+ATTESA, e la riprova parte solo con `scheda_dopo` None. La sua docstring promette di più. In telefono.sh, se la rilettura dopo `off` dà «errore», non segna PARZIALE.

### Rischi esclusi

- Non ho rieseguito né la suite del kernel né quella del CRM (indicazione del chiamante): mi fido di 221 passed sul CRM e dei test T78v–x.
- Non ho verificato il caso «copia conflitto» con due processi kernel che scrivono lo stesso `.gas_history.json` in contemporanea: non è riproducibile senza bot e CLI veri attivi insieme.
- Non ho verificato telefono.sh, installa.sh e il plist su macOS: niente launchctl o Tailscale in questo ambiente.
- Non ho verificato nel codice che il caricamento e il salvataggio della storia non la taglino in altri punti oltre alla compressione.

### Memoria

Riga **#873** aggiunta a `/home/user/Gas/.claude/agents/memoria_revisore.md`, con una lezione nuova: un predicato «il blocco è nella cronologia» va provato anche contro la compressione ripetuta della storia, non solo contro clear e file perso.

File rilevanti: `/home/user/Gas/gas.py`, `/home/user/Gas/modules/memory/store.py`, `/home/user/Gas/modules/telegram/bot.py`, `/home/user/Gas/modules/crm/scheda.py`, `/home/user/Gas/modules/crm/server.py`, `/home/user/Gas/scripts/crm/telefono.sh`, `/home/user/Gas/tests/test_unit_kernel.py`, `/home/user/Gas/tests/test_unit_crm.py`.

### Review #874 — delta su #869

## VERDETTO: APPROVATO CON RISERVE

Review #874, solo il delta rispetto al #873. Diff staged sul ramo claude/nifty-galileo-3k7kbm sopra 17cba359: 10 file, +584/−101, sha256 7b0d4c3f (ricontrollato prima e dopo, lo stage non è cambiato). Le tre riserve del #873 sono chiuse. Restano due riserve BASSE, nessuna bloccante: in nessun caso un'azione viene rieseguita.

Elementi del diff esaminati:
- `gas.py:1544` — nuova regex `_RE_TAG_ESITO_FIRMA`, con l'ID scritto come `[^\]\n]+`. Rischio (c), ID con caratteri strani: gli ID sono UUID (controllati da `_uuid_valido`). Un `]` dentro l'ID farebbe solo prendere un tag tronco, quindi diverso: al massimo un falso «non trovato», mai un falso «trovato». Il trattino lungo è identico a quello di `gas.py:3986`. Esito: ok.
- `gas.py:2033-2035` + `gas.py:2044` — i tag interi vengono raccolti da tutti i messaggi compressi e accodati al riepilogo, che ha ruolo user. Rischio (b), un doppione: il tag compare due volte (nei primi 300 caratteri e nella coda), ma `_esito_firma_in_storia` controlla solo che ci sia. Un doppione quindi non fa mai rifiutare un esito dovuto, e dentro la stessa compressione i tag sono già tolti dai doppioni. Esito: ok.
  - Rischio (a), testo che imita il tag: chi scrive come utente poteva già farlo prima, perché il controllo contava i messaggi user. In più gli servirebbe un UUID vero di una firma. Esito: ok.
  - **R-874-1 BASSA** (riserva): la raccolta prende i tag anche dai messaggi assistant e tool. Prima il controllo contava solo i messaggi user. Dopo la compressione, un testo esterno con un tag e un ID vero diventa testo del riepilogo user. Esempi: il modello rilegge `.gas_history.json` con read_file, oppure una pagina web. Effetto: la notifica dell'esito viene saltata. Correzione: raccogliere solo se `role == "user"`, che è anche il caso di T78y.
  - **R-874-2 BASSA** (riserva): i tag non hanno un tetto. A ogni compressione il riepilogo precedente viene ricompresso e i suoi tag si sommano. Il riepilogo cresce in linea con il numero di firme (circa 90 caratteri l'una), e su un Gas acceso h24 diventa pesante. Proposta: un tetto (gli ultimi N tag), oppure tenere solo i tag che il segno nel DB più l'ultimo clear non coprono già.
- `modules/memory/store.py:2084` — `ultimo_azzeramento_storia` ora legge `ORDER BY id DESC LIMIT 1`. Con AUTOINCREMENT gli id crescono sempre. I trigger che bloccano UPDATE e DELETE (`modules/memory/store.py:318` e `modules/memory/store.py:325`) non cambiano. La creazione con `IF NOT EXISTS` funziona anche su un DB vecchio. T78z prova il caso di una riga con ts futuro. Esito: ok.
- `scripts/crm/telefono.sh:180-186` — dopo un `off` riuscito, se la rilettura dà «errore» parte un avviso e PARZIALE=si, quindi uscita 2. Il controllo del funnel pubblico subito dopo resta valido sullo STATO riletto. Il test `test_telefono_spegni_rilettura_illeggibile_dopo_off_e_parziale` (`tests/test_unit_crm.py:3820`) parte da una configurazione «nostra» e controlla sia l'uscita 2 sia che manchi «OK: accesso». Esito: ok.
- `modules/crm/server.py:382-387` — la docstring di `_prossima_scheda` ora dice che il cambio dei dati non la usa. Corrisponde al codice: il rinvio dopo l'ultimo cambio resta un assegnamento diretto. Esito: ok.
- `tests/test_unit_kernel.py:8339-8355` — T78y: tag intatto dopo due compressioni forzate e `_esito_firma_in_storia` che dice True. Esito: ok.

Rischi esplicitamente esclusi:
- Non ho rieseguito le suite (kernel 1218 PASS, CRM 222 passed) né mypy: mi fido del tuo rilancio, perché il delta è piccolo e l'ho letto riga per riga.
- Non ho verificato `telefono.sh` contro un Tailscale vero: si può solo sul Mac.
- La crescita del riepilogo (R-874-2) è stimata, non misurata su una storia reale.

Guardrail: nessuno slicing nuovo della history (`self.history[-keep_msgs:]` c'era già prima, nella compressione, e non tocca la finestra); `_get_window` e il tetto delle 10 iterazioni non sono toccati; le eccezioni nuove sono intercettate e loggate.

Memoria: ho aggiunto la riga #874 più una lezione in coda a /home/user/Gas/.claude/agents/memoria_revisore.md. Il file è fuori stage e non è committato, come mi hai chiesto. Non ho creato .claude/.review_ok.

### Review #875 — delta su #874

## VERDETTO: APPROVATO CON RISERVE

Review #875, delta finale sul diff staged di claude/nifty-galileo-3k7kbm sopra 17cba359: 10 file, +630/−100, sha256 bcec1af2, verificato prima e dopo, stage invariato. Prima della review ho letto CLAUDE.md (sez. 5, 6, 8, 9), i finding R-873 e R-874 in stato_progetto.md e la memoria del revisore.

**Elementi esaminati**
- `gas.py:2034` — raccoglie i tag solo dai messaggi `role == "user"` (R-874-1). Rischio: che il filtro si possa aggirare. Esito: **riserva** (R-875-1). L'ho provato con uno script: un output di `read_file` con il tag nei primi 300 caratteri dà `_esito_firma_in_storia` False prima della compressione e **True dopo una sola compressione**. Succede perché `gas.py:2045` ricopia `[tool] {content[:300]}` dentro il riepilogo, che è un messaggio user. Alla compressione successiva il tag viene anche portato avanti intero (2 occorrenze trovate). Con il tag oltre i 300 caratteri il filtro tiene (False).
- `gas.py:2048` — tetto `tag_esiti[-_MAX_TAG_ESITO_RIEPILOGO:]` (costante a `gas.py:1545`). Rischio: Wall of Shame e ordine fra il filtro dei tag coperti e il tetto. Esito: **ok**. È un taglio di una lista di stringhe, non della history, quindi non è un antipattern. Il filtro `_tag_serve_nel_riepilogo` agisce dentro il ciclo, prima del tetto: le firme coperte da un clear **già non contano** nel tetto da 50. La correzione che proponevi al punto (b) c'è già.
- `gas.py:4017` — estrae l'ID con `rsplit("ID: ",1)[-1].rstrip("]").strip()`. Rischio: un ID estratto diverso da quello di `_tag_esito_firma`. Esito: **ok**. La regex `[^\]\n]+` esclude «]» e a capo, quindi sui tag veri l'estrazione è l'inverso esatto. Ogni ID diverso (non UUID, che contiene «ID: », con spazi) fa restituire None a `ts_esito_in_storia` per via di `_uuid_valido` (`modules/memory/store.py:410`), quindi il tag resta: si sbaglia sempre dalla parte sicura. Un'eccezione dà True a `gas.py:4023`.
- `tests/test_unit_kernel.py:8381` e `tests/test_unit_kernel.py:8394` — T78ab e T78ac. Rischio: test che passano anche senza la modifica. Esito: **ok**, il tag sta dopo 400 caratteri, quindi fuori da content[:300], e i test distinguono davvero. Manca però un test negativo per R-874-1 (tag in un output tool), che rientra in R-875-1.

**Risposte alle questioni**
- **(a)** Sicuro. `modules/memory/store.py:2023` usa INSERT OR IGNORE, quindi il segno di un ID si scrive una volta sola e il recupero non sposta il suo ts. Un segno scritto dopo il clear ha un ts maggiore e non è coperto. L'ID è un UUID4 e chiave della tabella, quindi non si riusa. Resta un caso: segno e clear si confrontano per ts fra due tabelle diverse, quindi un orologio che torna indietro può far coprire per errore un segno nuovo. L'effetto è il comportamento di prima («Nessuna modifica»), mai una riesecuzione. È trascurabile.
- **(b)** È una riserva da dichiarare, non da correggere ora: **R-875-2 BASSA**. Capita solo con più di 50 firme non coperte da quando c'è stato l'ultimo clear, cioè un Gas acceso h24 per mesi senza clear. In più l'operatore deve ricliccare Approva su una firma vecchia. L'effetto è un esito «recuperato» con il testo falso «interruzione o errore interno»; non si riesegue mai nulla. Ci sono due correzioni possibili, da fare in seguito:
  - un clear periodico;
  - quando un tag esce dal tetto, una riga nel DB che lo segni come coperto.
- **(c)** Sì. L'unico punto che genera il tag è `_tag_esito_firma`, e `_storia_esito_firma` lo mette solo nel primo blocco, che è role user. Nel codice di produzione nessun'altra scrittura contiene la stringa. Il buco è quello di R-875-1, non un'altra scrittura.
- **(d)** Confermo, il tetto non dipende dal formato dell'ID: è un taglio della lista. Con «id-000» `ts_esito_in_storia` dà None, quindi tutti i tag «servono» e T78ac prova solo il tetto, che è quello che deve fare.

**Riserve**
- **R-875-1 BASSA**: R-874-1 è chiusa solo a metà, il filtro di ruolo si aggira con una compressione. Per sfruttarlo serve l'UUID vero di una firma. L'effetto è che la notifica dell'esito non viene scritta, mai una riesecuzione. In parte il problema c'era già prima di questo diff. Correzione suggerita: nelle righe `[assistant]`/`[tool]` del riepilogo neutralizzare «NOTIFICA DEL KERNEL», più un test negativo.
- **R-875-2 BASSA**: oltre 50 firme non coperte senza clear, le più vecchie perdono il tag (vedi (b)). Va tracciata in stato_progetto.md.

**Cosa non ho verificato**
- Non ho rieseguito le suite complete: mi fido del tuo 1220/0 e 222 passed. Ho eseguito solo il mio script di prova.
- Non ho verificato se il bot Telegram toglie i pulsanti dopo la decisione, il che renderebbe R-875-2 ancora più rara: non ho letto `modules/telegram/bot.py`.
- Non ho riverificato la parte CRM, già coperta da #873 e #874.

La riga #875 e una lezione sono state aggiunte in coda a /home/user/Gas/.claude/agents/memoria_revisore.md, fuori stage. Come richiesto non ho committato, non ho creato `.claude/.review_ok` e non ho lanciato `commit_memoria_revisore.sh`. Lo script di prova è /tmp/claude-0/-home-user-Gas/16f9e0da-27ed-55e3-a7eb-e49dca6663b0/scratchpad/sonda875.py.

### Review #876 — delta su #875

## VERDETTO: APPROVATO CON RISERVE

Review #876 (delta su #875), fatta sul diff staged di claude/nifty-galileo-3k7kbm sopra main 17cba359: 10 file, +652/−101, sha256 4fc788b4 (ricontrollato a fine review, invariato). Ho fatto le tre letture obbligatorie: CLAUDE.md sez. 5, stato_progetto.md letto per le voci R-203-1 e R-87x, coda di memoria_revisore.md.

**Esito in breve.** R-875-1 è chiusa per il testo dei messaggi tool e assistant. Restano aperte due vie, entrambe BASSE: il nome della chiamata a strumento (sondata) e il testo del modello che arriva come messaggio user (letta nel codice, già esistente prima di questa fetta). In nessuno dei due casi l'azione viene rieseguita: si spegne solo la notifica dell'esito, e serve l'UUID vero della firma.

**Elementi del diff esaminati**

1. `gas.py:2045` — sostituisce «NOTIFICA DEL KERNEL» nel testo dei messaggi non-user, prima del taglio a 300 caratteri.
   - Rischio esaminato: varianti che ricompongono il tag.
   - Esito: ok.
     - Il predicato e la regex `_RE_TAG_ESITO_FIRMA` (`gas.py:1544`) cercano la stringa esatta, quindi minuscole, spazi, trattino diverso o caratteri Unicode simili non formano un tag valido.
     - `str.replace` toglie tutte le occorrenze. La stringa cercata non ha un prefisso uguale a un suffisso, quindi niente sovrapposizioni.
     - Il testo sostitutivo non la contiene, e un tag a cavallo del suo bordo dovrebbe contenere « (testo» o «)»: impossibile.
     - Il taglio a 300 caratteri non può creare un tag, perché il tag deve chiudersi con «]».
     - Prova eseguita: «NOTIFICA DEL NOTIFICA DEL KERNEL KERNEL» e la variante minuscola restano False dopo due compressioni.
2. `gas.py:2043` — ramo `tool_calls`: scrive «[assistant] chiamate tool: <nomi>» SENZA sostituzione.
   - Rischio esaminato: il nome è scelto dal modello. In `brains/claude_cli.py:80` lo schema è `"nome": {"type": "string"}`, senza elenco dei valori ammessi, e `brains/claude_cli.py:685` lo copia così com'è.
   - Esito: riserva **R-876-1 BASSA, sondata**. Ho messo un assistant con una tool_call il cui nome è il tag con l'UUID vero, con il segno nel DB e senza clear. Risultato: prima=False, dopo 1 compressione=True, dopo 2=True. Poi anche la raccolta di `gas.py:2034` lo tratta come vero.
   - Correzione proposta: applicare la stessa sostituzione a `names`, più un test.
3. `gas.py:2034` e `gas.py:2045` — i messaggi `role == "user"` non sostituiti (punto b).
   - Rischio esaminato: testo non dell'operatore che arriva come user.
   - Esito: riserva **R-876-2 BASSA, solo lettura del codice, già esistente e non introdotta da questo delta**. Il `compito` di `in_sottofondo` è scritto dal modello (`gas.py:5346`). Diventa il prompt user in `modules/sottofondo/__init__.py:904`. Il kernel `per_sottofondo` (`gas.py:5316`) usa `cls(root)` con `carica_storia` di default, quindi lavora sulla storia condivisa.
   - Conseguenza: un `compito` che contiene il tag esatto spegne il controllo di `gas.py:4008` già senza compressione.
   - Altre vie verso il ruolo user, tutte di fonte operatore: Telegram, voce, `registra_seguito`. Il riepilogo precedente è anch'esso user, ma le sue righe sono già sostituite, salvo i riepiloghi scritti prima di questa correzione in un `.gas_history.json` esistente: migrazione non coperta, BASSA.
   - Per rispondere alla domanda: sì, per i messaggi user R-875-1 resta aperta in questa forma. Va tracciata come riserva.
4. `gas.py:2045` (punto c) — la sostituzione agisce solo sulla variabile locale `testo` usata per la riga del riepilogo.
   - Rischio esaminato: alterazione della cronologia viva.
   - Esito: ok. I messaggi non compressi in coda restano intatti. Unico effetto: una notifica vera citata dal modello compare nel riepilogo come «NOTIFICA (testo non del kernel)», ed è voluto.
5. `tests/test_unit_kernel.py:8397` — T78ad (punto d).
   - Rischio esaminato: un test che non distingue la versione senza correzione.
   - Esito: ok. Ho tolto la sostituzione in una copia di gas.py nello scratchpad, senza toccare il repo. Lo scenario T78ad (output di tool con il tag vero) diventa prima=False, dopo=True, quindi rosso. Lo stesso per il testo assistant.
   - Limite: la sonda mette il segno con `segna_esito_in_storia` invece di `applica_firma`. La struttura del caso è identica.
   - Nota COSMETICA: T78ad non copre il ramo `role assistant` né il ramo `tool_calls`.

**Rischi esclusi**
- Non ho rieseguito la suite completa (1221 PASS dichiarati), solo la sonda mirata.
- R-876-2 non l'ho provata dall'inizio alla fine con un processo di sottofondo vero (serve claude-cli e un processo separato). È ricostruita dal codice.
- Non ho verificato se Groq o Gemini rifiutano da sé i nomi di strumento non dichiarati: rilevante solo per R-876-1 sugli altri cervelli. Con claude-cli la via è aperta.
- Gli altri 8 file del diff non li ho riesaminati: invariati rispetto a #875.

**Memoria del revisore**
- Ho aggiunto in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md` la riga #876 e una lezione.
- Il file è fuori dallo stage e non è committato: `commit_memoria_revisore.sh` non l'ho lanciato. Lo stage resta invariato.
- `.claude/.review_ok` non l'ho creato.

**File della sonda**
- `/tmp/claude-0/-home-user-Gas/16f9e0da-27ed-55e3-a7eb-e49dca6663b0/scratchpad/sonda876.py`
- `/tmp/claude-0/-home-user-Gas/16f9e0da-27ed-55e3-a7eb-e49dca6663b0/scratchpad/sonda876_mut.py`
- `/tmp/claude-0/-home-user-Gas/16f9e0da-27ed-55e3-a7eb-e49dca6663b0/scratchpad/mut/gas.py` (la copia mutata)

### Review #877 — delta su #876

## VERDETTO: APPROVATO

Review #877, delta sul diff staged del ramo claude/nifty-galileo-3k7kbm sopra main 17cba359. Ho ricalcolato lo sha256 dello stage: inizia con fb9e3dc2 e non è cambiato dopo che ho scritto in memoria. La riserva R-876-1 è chiusa e non ho trovato nuove vie.

Elementi esaminati:

- `gas.py:2041` — cosa fa: il nome di ogni chiamata a strumento passa per la stessa sostituzione «NOTIFICA DEL KERNEL» → «NOTIFICA (testo non del kernel)» prima di finire nel riepilogo.
  - (a) Nome None, vuoto o mancante: `or "?"` dà sempre una stringa, quindi nessuna eccezione. Con un nome che non è una stringa (int) o un `tc` che non è un dizionario si ha AttributeError, che viene preso dall'`except` a `gas.py:2070`: la compressione salta e la storia resta com'è, nessun crash. È lo stesso comportamento di prima: il `join` falliva già su un int.
  - (b) La storia viva non cambia: `str.replace` restituisce una stringa nuova, che finisce solo in `names` e poi nella riga `lines` a `gas.py:2045`. I messaggi della storia non vengono toccati.
  - Esito: ok.
- `tests/test_unit_kernel.py:8421` — cosa fa: costruisce una chiamata a strumento il cui nome è il tag vero di una firma approvata, senza blocco in storia e senza clear, poi controlla `_esito_firma_in_storia` prima e dopo la compressione forzata.
  - (c) Rischio esaminato: che il test passi anche senza la correzione. L'ho provato: in una copia del repo nello scratchpad ho tolto il `.replace` dal nome e rieseguito la suite. Risultato «1221 PASS, 1 FAIL»; l'unico rosso è T78ae con `prima=False dopo=True`, mentre T78ad resta verde. Il test distingue le due versioni.
  - Esito: ok.
- Contesto, `gas.py:4009` — il predicato cerca il tag intero solo nei messaggi con role user. La riga del riepilogo è role user, quindi senza la sostituzione il nome dello strumento bastava a spegnere la notifica: lo conferma la prova del punto (c).
  - Esito: ok.
- (d) Altre vie verso il riepilogo, controllate leggendo il codice:
  - Nomi di più chiamate uniti con ", ": il separatore rompe il tag, che a `gas.py:1544` richiede la sequenza continua «[NOTIFICA DEL KERNEL — esito firma umana, ID: …]».
  - Gli argomenti delle chiamate e il testo di un assistant che ha anche chiamate (ramo `elif`) non entrano nel riepilogo.
  - Per tool e assistant la sostituzione avviene prima del taglio a 300 caratteri.
  - Il riepilogo di una compressione precedente contiene già il testo sostituito, che l'espressione regolare non riconosce più.
  - Resta solo il testo con role user, cioè R-876-2, già nota e non rifatta qui.

Rischi esplicitamente esclusi:

- Non ho verificato il comportamento reale dell'adattatore claude-cli con nomi di strumento scritti liberamente dal modello: è possibile solo con una chiamata dal vivo, che qui non ho fatto. Mi sono fermato al livello della storia.
- Non ho rieseguito la suite CRM (222 passed secondo te) né la suite kernel sul codice non modificato: per quella mi fido del tuo 1222/0.
- Non ho rivisto gli altri file dello stage, che erano già stati coperti dalla #876.

Memoria: ho aggiunto la riga #877 in coda a /home/user/Gas/.claude/agents/memoria_revisore.md, che resta fuori dallo stage. Come richiesto non ho lanciato `commit_memoria_revisore.sh`, non ho committato e non ho creato `.claude/.review_ok`. La copia con la correzione tolta è in /tmp/claude-0/-home-user-Gas/16f9e0da-27ed-55e3-a7eb-e49dca6663b0/scratchpad/mut.

## §4bis VERDETTO DEL REVISORE SUL MERGE DI MAIN (af5e76a2)

Merge di `origin/main` (4c6b6589) nel ramo. Review #888-MERGE, sul diff in stage prima del commit.

## VERDETTO: APPROVATO

Oggetto: il merge di origin/main 4c6b6589 (34 commit sopra la base 17cba359) nel ramo claude/nifty-galileo-3k7kbm. È in stage e non è committato: 17 file, +2376/−353.
sha256 del diff staged: `0213b1ab9b905d088225efc18a5666247be43cc4ba29b315acffe72db409a72d`. L'ho calcolato con `scripts/hash_diff_staged.sh`, lo stesso metodo di `segna_review_ok.sh`, e resta uguale anche dopo che ho scritto in memoria, perché la memoria è fuori stage.

Prima della review ho letto CLAUDE.md, le parti utili di reports/stato_progetto.md e la memoria del revisore (#860–#887-MV).

**Elementi del diff esaminati**
- `.claude/agents/memoria_revisore.md:1813` — qui c'era l'unico conflitto, risolto tenendo entrambi i lati: le nostre righe fino a #877, poi da `.claude/agents/memoria_revisore.md:1814` le righe #873-MV…#887-MV della chat mani-voce. Rischio esaminato: righe perse o duplicate. Ho confrontato riga per riga, con conteggio, la versione di main e quella in stage: nessuna riga di main manca, nessuna è duplicata, nessun marcatore di conflitto rimasto. Rispetto al nostro HEAD ci sono solo aggiunte. — ok
- `gas.py:5326` — `_avvisa_richiesta_accodata` di main: manda l'avviso su Telegram quando una richiesta di sviluppo entra in coda; ogni errore viene registrato come warning e restituisce False (§9). Rischio esaminato: che tocchi la nostra logica delle firme. Non usa né la storia né il marcatore «NOTIFICA DEL KERNEL», e passa da `invia_notifica`. `_compress_history_if_needed`, `_esito_firma_in_storia`, `_segno_dopo_clear`, `clear_history` e `recupera_esito_firma` restano intatti (`gas.py:1544`, `gas.py:1545`, `gas.py:1969`, `gas.py:3998`, `gas.py:4031`, `gas.py:4227`). — ok
- `gas.py:5556` — `crea_richiesta(..., avvisa=self._avvisa_richiesta_accodata)`, l'unico punto di contatto con il ciclo degli strumenti. Rischio: che il ciclo si rompa. Il round-trip è coperto da T100c (`tests/test_unit_kernel.py:11833`) e da T100d (avviso fallito, richiesta creata lo stesso). — ok
- `modules/sviluppo/richieste.py:130` e `modules/sviluppo/richieste.py:188` — il nuovo parametro `avvisa` è tipizzato (`Callable` è importato) e la chiamata è protetta da try/except con fallback (§9). — ok
- Unione automatica di `gas.py` e `tests/test_unit_kernel.py`. Rischio: un'unione che non sia esatta. Ho confrontato le righe +/− senza le intestazioni @@:
  - le nostre righe (base→HEAD) sono identiche a quelle di stage contro main;
  - le righe di main (base→main) sono identiche a quelle di stage contro HEAD.
  Entrambi i file in stage passano il controllo di sintassi Python (`ast.parse`). I file che arrivano solo da main (cassetta, esiti, bot, voice/server, ci.yml, .gitignore, test) sono identici a main: in stage contro main differiscono solo gli 11 file del nostro lato. — ok
- `.github/workflows/ci.yml:215` (macchina di controllo) — aggiunge il passo che lancia la suite cassetta, con `if: always()` e `set -o pipefail`, come i passi vicini. Non indebolisce nessun gate e non aggiunge `paths-ignore`. — ok
- `.gitignore:60` e `.gitignore:62` (macchina di controllo) — aggiunge i file di stato `.gas_richieste_esiti.json` e `.gas_richieste_letti_voce.json` con i loro temporanei, coerenti con il fratello `.gas_richieste_uso.json`. Chiude R-879MV-1. — ok

**Wall of Shame**: nessuno slicing della storia nelle righe aggiunte (grep `[-N:]` vuoto); nessuno strumento simulato. Il tetto di 10 iterazioni resta a `gas.py:5880` e `_get_window` a `gas.py:2281`, entrambi invariati.

**Test**
- `kernel_merge.txt`: 1224 PASS, 0 FAIL, EXIT_KERNEL=0. Passano anche T78y, T78z, T78ad, T78ae (le nostre firme) e T100c, T100d (main).
- Suite cassetta + esiti lanciate da me: 206 passed. La copia di lavoro coincide con lo stage (`git diff` vuoto).

**Finding**
- Alta / media / bassa: nessuno.
- Cosmetica: nella memoria le righe -MV datate 26/11 vengono dopo le nostre del 29/11. È l'ordine delle due chat, non c'è nessun buco nel contatore e il suffisso -MV le distingue.

**Rischi esplicitamente esclusi**
- L'esito di `pytest_merge.txt` non l'ho atteso: era all'11% e ha un tetto di 1500 secondi. Copre i file del perimetro mani-voce (cassetta, esiti, richieste) e quelli del CRM, voce, hook e altri. L'esito va letto prima del commit.
- Il codice di main (cassetta.py, la logica di bot.py e voice/server.py) non l'ho rirevisionato nel merito: è già stato revisionato da #879-MV a #887-MV. Ho controllato solo che sia entrato intatto e che non interagisca con la parte firme.
- Il comportamento reale su Telegram e sul Mac non l'ho verificato: non si riproduce qui.

**Memoria**
- Riga contatore `#888-MERGE` (primo numero libero dopo #887-MV) e una lezione su come provare che un'unione automatica è esatta, aggiunte in coda a /home/user/Gas/.claude/agents/memoria_revisore.md, fuori stage.
- Come richiesto non ho committato, non ho creato `.claude/.review_ok` e non ho lanciato `commit_memoria_revisore.sh`.

## §4ter VERIFICA ESTERNA (agente nuovo, sul commit d403e5fc)

Esito: **APPROVATO CON RISERVE**. Verdetto integrale pubblicato come commento sulla PR:
https://github.com/Gasss23/Gas/pull/423#issuecomment-7265325700

Finding e cosa ne è stato:
- V-1 (BASSA): §2 e §3 del dossier non coerenti (riga del dossier duplicata, §3 con la storia di main).
  Corretto: §2 è il diff del worktree contro `origin/main`, §3 elenca solo `origin/main..HEAD`.
- V-2 (BASSA): migrazione — i `clear` fatti prima di questo codice non sono registrati, e il recupero avrebbe
  scritto il testo falso «interruzione». Chiuso dal ricontrollo: il testo ora dice la causa vera.
- V-3 (BASSA): §6 diceva «nessuna run CI». Corretto.

Seconda verifica esterna (agente nuovo, sul commit `783332f8`, dopo il ricontrollo): **APPROVATO CON RISERVE**, verdetto
integrale nel commento https://github.com/Gasss23/Gas/pull/423#issuecomment-7281357735 (pubblicato dall'agente
principale come copia: il verificatore non aveva strumenti di scrittura). Ha rieseguito kernel (1229/0) e CRM (223).
- V-1 (BASSA): il motivo del `neutral` non era provato → confermato dall'output del check: i file `scripts/crm/` rientrano
  nella macchina del bot (`scripts/bot_esito.py`, prefisso `scripts/`).
- V-2 (BASSA): conteggio del kernel in CI non riprodotto → confermato: 1231 in CI = 1229 + 2 test che girano solo lì.
- V-3 (BASSA): è R-876-2, già dichiarata. V-4 (COSMETICA): dossier lungo.

## §4quater VERIFICA AUTOMATICA DEL BOT (check `verifica-bot`, sempre neutral: decide l'operatore)

Verdetti integrali nei commenti del bot sulla PR #423 e nell'output del check di ogni commit.
- `dc7ac79f` — APPROVATO CON RISERVE. V-1 (BASSA): §2 del dossier con riga duplicata e totali sbagliati →
  corretto. V-2 (BASSA): alla prima compressione il tag entrava comunque intero, e i test T78ab e T78ac lo
  mettevano in una posizione che il kernel non usa → corretto nel ricontrollo.
- `1207b3ef` — APPROVATO CON RISERVE. V-1 (BASSA): i riepiloghi di compressione scritti PRIMA di questa PR non
  neutralizzano il tag citato da un output di tool: può spegnere una notifica (mai riesecuzione). Preesistente:
  **riserva aperta**. V-3 (BASSA): numero di test kernel diverso fra CI e locale → spiegato in §5.
- `cf544ad6` — APPROVATO CON RISERVE. V-1 (BASSA): `telefono.sh spegni` poteva dire «OK» con il collegamento
  ancora acceso → corretto (commit `94206b1f`, review #889). V-2 (COSMETICA): in `scheda.py` il controllo della
  password delle copie ripete un valore e il docstring parla di «due percorsi» con tre voci → **riserva cosmetica**.
- `8c0203b9` — APPROVATO CON RISERVE (primo tentativo annullato: tutti i modelli del bot erano falliti; rilanciato).
  V-1 (BASSA): la copertura del `clear` dipendeva dall'orologio → corretto nel ricontrollo. V-2 (BASSA): lock della
  scheda senza limite di tempo e `except OSError` troppo largo in `aggiorna` → **riserva aperta** (vedi R-868-3).
  V-3 (COSMETICA): la descrizione della PR riportava 1224 test kernel → corretta.
- `783332f8` — APPROVATO CON RISERVE. V-1 (BASSA): aspettare la `unit-suite` su quel commit → verde (kernel 1231/0).
  V-2 (COSMETICA): §3 non può elencare il commit del dossier stesso. V-3 (COSMETICA): `_tag_serve_nel_riepilogo` apre
  una connessione SQLite per ogni tag a ogni compressione → riserva cosmetica.

## §4quinquies VERDETTO DEL REVISORE SUL FIX DI `telefono.sh` (commit `94206b1f`)

Fix del V-1 del bot su `cf544ad6`. Review #889, sul diff staged prima del commit.

## VERDETTO: APPROVATO

Ho letto le fonti richieste: CLAUDE.md (sezioni 5, 8 e 9), reports/stato_progetto.md (solo l'inizio) e la coda di .claude/agents/memoria_revisore.md.

**Elementi del diff esaminati**
1. `scripts/crm/telefono.sh:187` — dopo un `serve --https=443 off` uscito con 0, il nuovo `case "$STATO" in nostro*)` scatta quando la rilettura dice ancora «nostro» o «nostro pubblico». In quel caso stampa «ATTENZIONE: … risulta ancora acceso» e imposta PARZIALE=si.
   - Rischi esaminati: (a) sintassi sotto `set -euo pipefail` e alterazione dei rami vicini. (d) compatibilità con bash 3.2.
   - Esito: ok. `bash -n` passa. Il `case` sta dopo il `fi` del controllo errore (`scripts/crm/telefono.sh:183`) e dentro il ramo `then` dell'`off`. Il ramo off-fallito, il ramo `errore)` esterno e il controllo `*pubblico*` (`scripts/crm/telefono.sh:199`) sono invariati.
   - Con «nostro pubblico» escono entrambi gli avvisi, il che è corretto.
   - Su bash 3.2: un pattern glob, un commento dopo `)`, `;;` sulla stessa riga del comando ed `esac` sono costrutti POSIX, nessun problema.
   - Il caso «errore» non arriva a questo `case` perché non corrisponde a `nostro*`, quindi niente doppio avviso.
2. `tests/test_unit_crm.py:3833` — il test nuovo usa una configurazione «nostra» (gestore unico "/" verso 127.0.0.1:8770 su `NOME_TS:443`). Inserisce dopo lo shebang del finto tailscale la riga `[ "$1" = serve ] && [ "$4" = off ] && exit 0`, che corrisponde agli argomenti reali `serve --yes --https=443 off` ($4=off). Così `off` esce con 0 senza cambiare la configurazione.
   - Rischio esaminato: (e) un test che passerebbe anche senza il fix.
   - Esito: ok. Senza il fix lo script arrivava a «OK: accesso dal telefono spento» con uscita 0. Il test controlla `returncode == 2`, «ancora acceso» nello stderr e l'assenza di «OK: accesso», quindi distingue davvero. Per le altre chiamate la catena `&&` è falsa e il finto prosegue con il suo corpo normale.
3. Contesto, `scripts/crm/telefono.sh:134` — `stato_serve` dà «nostro» solo se i gestori di `NOME:443` sono esattamente {"/"} e il proxy coincide con la nostra destinazione. Altre porte, altri percorsi o altri proxy danno «altro», e un funnel su qualsiasi porta aggiunge solo « pubblico».
   - Rischio esaminato: (b) un falso allarme su una configurazione che non è nostra.
   - Esito: ok. «altro» e «libero» non iniziano con «nostro», quindi il nuovo `case` non li tocca.
4. `reports/ultimo_report.md:15` — una riga di nota. È coerente con il diff e fuori dal perimetro.

**(c) Test**: non ho rieseguito i 35 test del telefono come richiesto. Ho rieseguito solo i 2 più vicini al fix (`-k "off_riuscito_ma_ancora_nostro or rilettura_illeggibile"`): 2 passed.

**Finding**
- ALTA: nessuno.
- MEDIA: nessuno.
- BASSA: nessuno.
- COSMETICA: nessuno.

**Rischi esclusi**
- Il comportamento del vero `tailscale serve off` su macOS, cioè se può davvero uscire con 0 lasciando la configurazione, non l'ho verificato: non si riproduce qui, ho controllato solo il finto.
- Un vero bash 3.2 non l'ho provato: non c'è in quest'ambiente. Il giudizio di compatibilità si basa sui costrutti usati, tutti POSIX.

**Coerenza col progetto**: il motore (gas.py, brains, finestra, tetti) non è toccato. Il fix va nella direzione «robustezza > potenza»: lo script non dichiara più «spento» un accesso che risulta ancora acceso.

**sha256 del diff staged** (stesso metodo di scripts/hash_diff_staged.sh): `1523be608262757bec6aa13d23e6e6d4cf4c6bdc94fc9896f5e93ba7359a9418`

**Memoria**: ho aggiunto la riga #889 (l'ultima era #888) in coda a /home/user/Gas/.claude/agents/memoria_revisore.md. È fuori stage e non è committata. Non ho creato `.claude/.review_ok` e non ho lanciato `commit_memoria_revisore.sh`.

File rilevanti: /home/user/Gas/scripts/crm/telefono.sh, /home/user/Gas/tests/test_unit_crm.py, /home/user/Gas/reports/ultimo_report.md, /home/user/Gas/.claude/agents/memoria_revisore.md

## §4sexies VERDETTI DEL REVISORE SUL RICONTROLLO DELLE FIRME (commit `1498c471`)

Correzioni del ricontrollo con Opus (§1 punto 6), revisionate sul diff staged prima del commit: la prima review sul diff completo, la seconda sul delta che risponde alle sue riserve.

### Review #890

## VERDETTO: APPROVATO CON RISERVE

Review #890, ricontrollo della PR #423 dopo bot e verifica esterna. Ramo claude/nifty-galileo-3k7kbm, stage di 3 file (+124/−62). Lo sha256 di `scripts/hash_diff_staged.sh` è 99e62663fa366b9e1287a7ff99423d12649995da6cf6a29739a6529060072408: identico all'inizio e alla fine della review, quindi lo stage non è cambiato.

Letture fatte prima della review: CLAUDE.md (sezioni 5, 8, 9, 10), i finding aperti in reports/stato_progetto.md, la memoria del revisore (lezioni di #873–#877 sulla compressione e sul filtro di ruolo, e quelle su mutanti e copie dell'indice).

### Elementi del diff esaminati

1. `modules/memory/store.py:335` — nuova tabella `esiti_coperti_da_clear` (approval_id PK con FK, solo inserimenti); i trigger sono a `modules/memory/store.py:348`.
   - Rischio: che la tabella non venga creata su un DB esistente; che si possa riscrivere.
   - Sonda: DB creato con lo store di origin/main, con un segno, poi riaperto col codice nuovo. Tabella e trigger vengono creati all'apertura (`_init_schema` gira in `__init__`). UPDATE, DELETE e INSERT OR REPLACE (con recursive_triggers ON) risultano tutti bloccati.
   - Esito: **ok**.

2. `modules/memory/store.py:2073` / `modules/memory/store.py:2084` — `registra_azzeramento_storia` scrive i due INSERT (storia_azzerata, poi copia dei segni con INSERT OR IGNORE … SELECT) e fa un solo commit.
   - Rischio: commit parziale.
   - Sonda: un trigger che rompe il secondo INSERT dà False, e storia_azzerata passa da 0 a 0 righe (rollback del context manager di sqlite3). `_connect()` esegue solo PRAGMA prima del DML, quindi nessun commit implicito.
   - Con la tabella cancellata: `esito_coperto_da_clear` dà None e il clear dà False, senza righe scritte. Con un UUID non valido dà False; con la memoria degradata None/False.
   - Esito: **ok**.

3. `modules/memory/store.py:2092` e `gas.py:4034` / `gas.py:4047` — `esito_coperto_da_clear` / `_esito_coperto_da_clear`: None o eccezione valgono «non coperto», cioè si riscrive l'esito e non si riesegue mai.
   - La semantica equivale a quella di prima in ordine reale («esiste un clear dopo il segno» equivale a «l'ultimo clear è dopo il segno»), ma ora senza orologio.
   - Il mutante M9 («coperto se esiste un clear qualsiasi») viene ucciso da T78x e T78z.
   - Concorrenza fra processi: ragionata, non provata. Il primo INSERT prende il lock RESERVED, quindi un segno di un altro processo entra o prima (coperto) o dopo il commit (non coperto, e allora si riscrive).
   - Esito: **ok**, ma il test manca (vedi R-890-3).

4. `gas.py:4022` / `gas.py:4030` — `_tag_serve_nel_riepilogo`: `is not True`, quindi nel dubbio il tag resta.
   - Gli ID non UUID di T78ac danno False, quindi il tag serve e si applica il tetto.
   - Esito: **ok**.

5. `gas.py:2050` — il tag viene tolto dall'estratto dei messaggi user; i tag arrivano solo da `gas.py:2059` (lista filtrata, tetto 50).
   - Sonda: un tag coperto in testa al blocco è assente dal riepilogo già alla prima compressione. Un tag non coperto compare una volta sola. Il riepilogo inizia sempre con role user (`_get_window` è salvo). Un messaggio fatto solo di un tag non lascia righe vuote.
   - Il marcatore INPUT ESTERNO / SOLO INTERNO si calcola su `to_compress`, quindi questo cambio non lo tocca. T72g e T103j sono verdi nel run del chiamante.
   - Esito: **riserva** (R-890-2).

6. `gas.py:4267` / `gas.py:4269` — `gia_notificato` letto dal DB e i tre testi nuovi.
   - Sonda A: segno presente, clear con memoria degradata, poi recupero. Lo stato è «finita», le esecuzioni 0, e il testo dice «già stato notificato… (persa, ripristinata da un backup o compressa)», mentre la causa vera è un clear.
   - Esito: **riserva** (R-890-1).

7. `tests/test_unit_kernel.py:8368` / `tests/test_unit_kernel.py:8378` — T78z con l'orologio spostato in avanti.
   - Sonda: il clear spostato in avanti scrive davvero la riga (1 riga, ts > adesso + 900000), quindi il test non passa a vuoto.
   - Il controllo di `tests/test_unit_kernel.py:8328` (T78v sul testo) e quelli di `tests/test_unit_kernel.py:8403` / `tests/test_unit_kernel.py:8418` falliscono col codice vecchio: in kern_vecchio2.txt sono FAIL T78v-testo, T78z, T78ab e T78ac (1222 PASS, 4 FAIL).
   - Esito: **ok**.

Contesto, non nel diff:
- `gas.py:4230` (`recupera_esito_firma`) non chiama né `applica_firma` né l'esecutore.
- `modules/telegram/bot.py:1254` chiama il recupero solo al click su Approva, quando c'è già un'esecuzione registrata.
- Risposta al punto (a): in nessun ramo un'azione viene rieseguita (sonda A: 0 esecuzioni).

### Prove rilanciate da me (su una copia dell'indice, mai sul worktree)

- Mutanti: 5 uccisi su 7.
  - M1 (niente copia dei segni): T78w, T78z, T78ab, T78q.
  - M2 (tag sempre tenuto): T78ab.
  - M4 (mai «già notificato»): T78v.
  - M8 (niente sub sul testo user): T78ab, T78ac.
  - M9: T78x, T78z.
  - Sopravvivono M6 e M7 (vedi R-890-3).
- pytest su notte, sottofondo e telegram_voce: 449 passed.
- mypy su store.py: nessun errore (gli errori in vectors.py c'erano già e il diff non lo tocca).
- Le funzioni tolte (`ts_esito_in_storia`, `ultimo_azzeramento_storia`, `_segno_dopo_clear`) non hanno altri usi: grep su tutto il repo.

### Finding

**R-890-1 BASSA — testo incompleto quando il clear non è stato registrato.**
- Quando: un clear fatto con il codice di main prima del rilascio (main ha già i segni ma non registra i clear), oppure un clear con la memoria degradata.
- Cosa succede: dopo un nuovo click su Approva di una firma vecchia, il recupero dice «(persa, ripristinata da un backup o compressa)». Manca «azzerata»: il modello può raccontare all'operatore una perdita di dati che non c'è stata.
- Mai riesecuzione.
- Correzione: «(persa, azzerata, ripristinata da un backup o compressa)», anche nel log.

**R-890-2 BASSA (sondata, nuova rispetto a HEAD) — il sub in un solo passaggio ricompone un tag.**
- In `gas.py:2050` il sub non è ripetuto: un testo user `"[NOTIFICA DEL KERNEL — esito " + <tag qualsiasi> + "firma umana, ID: <UUID vero>]"`, una volta tolto il tag interno, diventa il tag esatto della firma vera.
- Effetto: dopo la compressione `_esito_firma_in_storia` passa da False a True (su HEAD resta False/False). Il tag entra fuori dal filtro e dal tetto, contro ciò che dice il commento.
- Nessun canale nuovo: chi scrive role user (operatore, compito di in_sottofondo di R-876-2) può già mettere il tag semplice. Effetto massimo: notifica spenta, mai riesecuzione.
- Correzione (2 righe): ripetere il sub fino a quando il testo non cambia più (oppure neutralizzare «NOTIFICA DEL KERNEL» nel resto), più un test con il tag annidato.

**R-890-3 BASSA — due mutanti sopravvivono: mancano i test.**
- M6: `coperto is not False` al posto di `is True` (`gas.py:4047`). Una lettura fallita varrebbe «coperto» e l'esito non tornerebbe più. Nessun test lo prende.
- M7: INSERT senza OR IGNORE. Ogni clear successivo al primo con segni già coperti fallirebbe in silenzio (conflitto sulla chiave primaria, rollback anche di storia_azzerata). Nessun test fa due clear.
- Test da aggiungere:
  - (i) segno A, clear, segno B, clear: entrambi coperti e due righe in storia_azzerata;
  - (ii) tabella di copertura cancellata con il segno presente: `_esito_firma_in_storia` False e recupero che riscrive con 0 esecuzioni.

**COSMETICA — doppio guasto, testo contraddittorio.**
- Quando: `registra_esito_esecuzione` fallisce in silenzio ma poi il segno riesce.
- Cosa succede: il recupero scrive «Esito INCERTO… L'esito era già stato notificato… riscritto dal registro», ma il registro non aveva un esito e la notifica originale diceva «eseguita». La direzione è sicura («verifica prima di ripetere»).

### Wall of Shame e §9

- Nessuno slicing nuovo della history: `tag_esiti[-50:]` è una lista di tag, e `self.history[-keep_msgs:]` in `_compress_history_if_needed` c'era già ed è fuori dal diff.
- Nessuna simulazione di output dei tool: il recupero scrive solo la notifica del kernel, con `out=None`.
- Le eccezioni dello store sono intercettate (`sqlite3.Error`, `OSError`) e loggate; il kernel ha `except Exception` su ogni lettura nuova.
- Cap di 10 iterazioni, cap di 8k sugli output e `_get_window` non toccati.

### Cosa NON ho verificato

- Concorrenza reale fra due processi (bot e CLI) sul clear: solo ragionata sui lock di SQLite (RESERVED dal primo INSERT, timeout 10 s), non riprodotta. Anche il caso WAL non è provato.
- Il comportamento sul Mac e sulla VPS (versione di SQLite diversa): non riproducibile qui.
- La suite pytest completa: ho girato solo le tre suite collegate. Il kernel completo (1226 PASS) l'ho letto da kern_nuovo.txt del chiamante, senza rilanciarlo, come chiesto.

### Memoria

Riga #890 più una lezione aggiunte in coda a /home/user/Gas/.claude/agents/memoria_revisore.md, fuori stage (git status « M»). Non ho committato, non ho creato `.claude/.review_ok` e non ho lanciato `commit_memoria_revisore.sh`.

File utili nello scratchpad:
- sonde: /tmp/claude-0/-home-user-Gas/16f9e0da-27ed-55e3-a7eb-e49dca6663b0/scratchpad/rev890/sonda1.py, /tmp/claude-0/-home-user-Gas/16f9e0da-27ed-55e3-a7eb-e49dca6663b0/scratchpad/rev890/sonda2.py, /tmp/claude-0/-home-user-Gas/16f9e0da-27ed-55e3-a7eb-e49dca6663b0/scratchpad/rev890/sonda3.py
- uscite dei mutanti: /tmp/claude-0/-home-user-Gas/16f9e0da-27ed-55e3-a7eb-e49dca6663b0/scratchpad/rev890/out_M6_none_coperto.txt, /tmp/claude-0/-home-user-Gas/16f9e0da-27ed-55e3-a7eb-e49dca6663b0/scratchpad/rev890/out_M7_senza_ignore.txt (le altre accanto, con lo stesso schema di nome)

### Review #891

## VERDETTO: APPROVATO

Review #891 (solo il delta). Ramo claude/nifty-galileo-3k7kbm, PR #423. Stage di 3 file, +193/−62. Lo sha256 calcolato con `scripts/hash_diff_staged.sh` è `abec0bf8b48e3b405f08cd9079ab8ddaa42ed8fdee235c1dc37babe335af49d3`: è lo stesso prima e dopo aver scritto la memoria, che resta fuori stage. Ho fatto le tre letture obbligatorie: CLAUDE.md §5, stato_progetto.md (letto con grep mirato) e memoria_revisore.md.

### Elementi del diff esaminati
- `gas.py:1548`: `_togli_tag_esito` ripete il sub finché il testo smette di cambiare. Rischi controllati: ciclo infinito e rimozione di testo che non è un tag.
  - **Ciclo**: la regex inizia con un letterale e non può trovare una stringa vuota. Ogni passaggio che cambia il testo lo accorcia, quindi i passaggi sono al più len/48 e il ciclo termina.
  - **Testo non-tag**: al punto fisso non resta nessuna occorrenza (un sub che trova qualcosa cambia sempre il testo). Se l'ID è un UUID, `tag in testo` implica un'occorrenza, quindi in uscita nessun tag esatto. Fuzz su 200.000 stringhe fatte di frammenti (prefisso, "firma umana, ID: ", "]", "\n", UUID…): 0 tag rimasti e 0 stringhe senza tag modificate. Dal secondo passaggio in poi si tolgono solo i pezzi che, insieme, formano un tag, cioè proprio quello che va tolto.
  - Esito: ok.
- `gas.py:2061`: la funzione è usata solo per l'estratto dei messaggi user. Rischio controllato: ricomposizione tra righe o col taglio a 300 caratteri.
  - Né il prefisso né l'ID possono contenere "\n", quindi non c'è ricomposizione tra righe del riepilogo.
  - `testo[:300]` è una parte di un testo senza occorrenze, quindi è senza occorrenze anche lui.
  - Sonda end-to-end: tre livelli di annidamento con l'ID vero all'esterno, poi una seconda compressione con lo stesso testo. `_esito_firma_in_storia` resta False prima, dopo la prima e dopo la seconda compressione.
  - Esito: ok, R-890-2 chiusa.
- `gas.py:2065` e `gas.py:2053` (punto d): la `replace` sul testo non-user e sui nomi delle chiamate a strumento. Rischio controllato: ricomporre «NOTIFICA DEL KERNEL». Non può succedere, per tre motivi:
  - la stringa non ha bordi (non ha un prefisso proprio uguale a un suffisso), quindi non ci sono occorrenze sovrapposte saltate;
  - la sostituzione inizia con «NOTIFICA (» e nessun suffisso del pattern combacia; finisce con «)», che nel pattern non c'è;
  - il separatore dei nomi «, » non compare in «NOTIFICA DEL KERNEL».

  Fuzz: 0 casi. Sonda: tag annidato nel testo dell'assistant, in un nome di chiamata e nel testo del tool → firma non in storia, e nessun «NOTIFICA DEL KERNEL» nel riepilogo. Esito: ok.
- `gas.py:4282` e `gas.py:4312`: «azzerata» compare nel testo riscritto e nel log. Sonda A, con `registra_azzeramento_storia` che fallisce e poi un clear: stato «finita», testo con «azzerata», senza «interruzione o errore interno». `tests/test_unit_kernel.py:8330` lo verifica. Esito: ok, R-890-1 chiusa.
- `tests/test_unit_kernel.py:8486` (T78ag): due firme con un clear dopo ciascuna. Il secondo clear ricopia anche il primo segno: senza OR IGNORE l'errore di chiave annulla tutta la transazione, compresa la riga in storia_azzerata (righe=1). Esito: ok, uccide M7.
- `tests/test_unit_kernel.py:8500` (T78ah, punto b): lo DROP TABLE agisce sul DB `<mkdtemp>/.gas_memory.db` di `kernel_tmp` (`default_db_path(root)`, modules/memory/store.py:472). La spia `_spia75` modifica solo l'istanza e il test dopo (T78q) usa un kernel nuovo, quindi nessun effetto su altri test. Il controllo `_rec78ah is not None` uccide M6: nel mutante `kern_mut.txt` riporta «None esecuzioni=1/1». Il conteggio delle esecuzioni prova che l'azione non viene rieseguita. La preparazione è la stessa di T78v, che è già verde in CI. Esito: ok, R-890-3 chiusa.
- Contesto, punto c: `gas.py:4278`. `gia_notificato` richiede `is True`, e il delta non tocca la via di lettura.
  - Sonda B, segno illeggibile (`esito_in_storia` → None) più cronologia persa: stato «finita», testo con la causa classica «interruzione o errore interno», che può essere falsa. Nessuna riesecuzione.
  - Sonda C, copertura illeggibile: riscrive col testo «già stato notificato… azzerata».
  - Sonda D, copertura che solleva un'eccezione: la firma risulta non in storia e il tag resta nel riepilogo (§9).
  - La COSMETICA del doppio guasto resta tale.
- Wall of Shame: il diff non introduce slicing della storia né simulazione di tool.

### Finding
- **COSMETICA**: il commento in `gas.py:4276` dice ancora «(persa, ripristinata o compressa)», senza «azzerata». Il log in `gas.py:4312` non dice «ripristinata».
- **COSMETICA**: `_togli_tag_esito` ha un costo quadratico nella profondità di annidamento. Misurato: 4 KB → 0,3 ms, 52 KB → 34 ms, 210 KB → 0,56 s. La funzione legge solo testo user, scritto dall'operatore (Telegram limita i messaggi a 4096 caratteri). Il testo esterno passa dalla `replace`, che è lineare.
- **COSMETICA (dal #890, non cambiata)**: doppio guasto, cioè segno illeggibile più cronologia persa → la causa detta nel testo è quella classica. Riguarda solo le parole, mai una riesecuzione.
- Nessuna riserva ALTA, MEDIA o BASSA.

### Cosa NON ho verificato (e perché)
- Non ho rilanciato la suite completa del kernel. Ho letto le tue prove in /tmp/claude-0/-home-user-Gas/16f9e0da-27ed-55e3-a7eb-e49dca6663b0/scratchpad/kern_nuovo2.txt (1229 PASS, 0 FAIL) e /tmp/claude-0/-home-user-Gas/16f9e0da-27ed-55e3-a7eb-e49dca6663b0/scratchpad/kern_mut.txt (1225 PASS, 4 FAIL: esattamente T78v, T78af, T78ag, T78ah). Me l'avevi chiesto, e girano sul codice uguale allo stage (worktree identico allo stage per i 3 file).
- Non posso provare che `modules/memory/store.py` sia invariato rispetto a 99e62663: lo stage precedente non è più ricostruibile. Le righe citate nel #890 coincidono ancora: modules/memory/store.py:335 è la CREATE TABLE e modules/memory/store.py:2084 l'INSERT OR IGNORE.
- CI e comportamento su VPS con Telegram vero non verificati: fuori dalla sessione.

### Memoria
La riga `#891 — 2026-11-30 — APPROVATO — …` è in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md`, più una lezione nuova. La lezione: per provare che una `str.replace` non ricompone la parola che neutralizza, controllare che la parola non abbia bordi e che la sostituzione non inizi né finisca con una sua parte; poi confermare con un fuzz a frammenti. Il file è FUORI stage e non è committato. Non ho creato `.claude/.review_ok` e non ho lanciato `commit_memoria_revisore.sh`.

Le sonde stanno in /tmp/claude-0/-home-user-Gas/16f9e0da-27ed-55e3-a7eb-e49dca6663b0/scratchpad/rev891: fuzz.py, e2e.py, doppio.py.

## §4septies VERDETTO DEL REVISORE SUL 2° MERGE DI MAIN (commit `6d97860f`)

Merge di `origin/main` (79ac26b0: PR #422, #428, #432–#434 ed esecutore delle richieste) nel ramo, fatto al «mergia» dell'operatore perché la PR era in conflitto con main. Conflitti solo in memoria, bacheca, stato (tenuti entrambi i lati) e nei report di sessione (tenuti quelli del ramo). Review #914-MERGE, sul diff in stage prima del commit.

## VERDETTO: APPROVATO CON RISERVE

Review #914-MERGE: secondo merge di origin/main 79ac26b0 (PR #422, #428, #432–#434) nel ramo claude/nifty-galileo-3k7kbm (PR #423). Merge in stage, non committato. Hash del diff staged (sha256) uguale all'inizio e alla fine: 416400b52d6253556c26b071e82bb65f799c1c85b72953793c93def1668e564a. Ho letto prima CLAUDE.md, reports/stato_progetto.md e la memoria del revisore.

### Integrità del merge (provata)
- **File toccati solo da main (22)**: identici a MERGE_HEAD, blob per blob. Tra questi bot.py, server.py, modules/sviluppo/*, bot_esito.py, ci.yml, .gitignore, i test, la voce e il funnel di Luca.
- **File toccati solo dal ramo (11)**: identici a HEAD (crm, store.py, scripts/crm/*, test crm e kernel).
- **Controlli generali**: nessun conflitto rimasto (`ls-files -u` vuoto), `--check` pulito, 0 marcatori di conflitto, nessun carattere invisibile (Cf) nuovo in memoria, stato, bacheca e gas.py.
- **Memoria del revisore**: è HEAD più le 45 righe di main in coda. Confronto a multiinsieme: 0 righe perse da HEAD, 0 da main, 0 righe estranee, nessun doppione nuovo.
- **reports/stato_progetto.md**: è MERGE_HEAD più la sola riga del ramo (la 9). L'intestazione «Ultimo aggiornamento» è quella di main, che è la più recente. Ho contato le voci: nessun doppione.
- **reports/bacheca.md**: unione esatta, una riga per lato, nessuna riga persa, nessuna doppia.

### Elementi del diff esaminati
- `gas.py:436` — l'unico cambiamento di main a gas.py: 4 righe nel prompt di sistema («RICHIESTE DI SVILUPPO… lo fa SOLO il codice di Gas»). Rischio: che l'unione automatica tocchi la logica delle firme. Ho confrontato le righe +/− tra base e ciascun lato con quelle tra stage e l'altro lato: unione esatta su entrambi i lati. **ok**
- `gas.py:2482` — `clear_history` e la registrazione dell'azzeramento a `gas.py:2488` (tabella `storia_azzerata` a `modules/memory/store.py:311`). Rischio: spostamenti o modifiche nel merge. Il corpo è identico a HEAD, solo spostato di +4 righe. Lo stesso vale per `_togli_tag_esito` (`gas.py:1552`), `_compress_history_if_needed` (`gas.py:1984`), `_esito_firma_in_storia` (`gas.py:4018`) e `recupera_esito_firma` (`gas.py:4245`). **ok**
- `tests/test_unit_kernel.py:8637` — la guardia statica T78p («un click alla volta») sul bot.py di main. Rischio: che i nuovi rami annullo/merge/conferma passino i gestori a thread. Il test è verde; la suite kernel dà 1229 PASS, 0 FAIL (EXIT=0), come prima del merge. **ok**
- `tests/test_unit_kernel.py:8300` — il percorso `_riprova_orfana` → `recupera_esito_firma` col bot.py unito. Verde. **ok**

### Punto (a): le firme non sono toccate (contesto, file di main)
- `/clear` resta intercettato prima del nuovo blocco annullo/merge di main (`modules/telegram/bot.py:961`, contro `modules/telegram/bot.py:987`).
- `_riprova_orfana` (`modules/telegram/bot.py:1294`, con la chiamata a `recupera_esito_firma` a `modules/telegram/bot.py:1307`) è fuori dai blocchi modificati da main.
- cassetta ed esecutore non importano né la memoria né gas, e non toccano la cronologia. Le risposte senza turno della voce non scrivono in storia.
- Sonda: un `/clear` di Telegram con una domanda di annullo in attesa esegue il clear e lascia la domanda in attesa. Il clear quindi funziona e le firme non c'entrano. È la nota COSMETICA già registrata (#894-MV, «ritorni anticipati»), documentata in reports/mani_voce_piano.md: non è un finding nuovo.

### Punto (c): macchina di controllo
- `scripts/bot_esito.py:85`: main aggiunge solo voci a MACCHINA_BOT (prefisso `modules/sviluppo/`, prompt dell'esecutore, 4 test).
- `.github/workflows/ci.yml:223`: main aggiunge solo un passo per la suite dell'esecutore, con `set -o pipefail` e `if: always()`.
- Nessun controllo è stato indebolito: perimetro, hook, settings e gli script check_* non sono toccati.
- **La #423 resta «macchina del bot»** (check verifica-bot neutral, decide l'operatore). La causa sono `scripts/crm/com.gas.crm.plist`, `installa.sh` e `telefono.sh`, che rientrano nel prefisso `"scripts/"` (`scripts/bot_esito.py:68`). Era già così prima del merge: provato con `tocca_macchina_bot` sui file della sessione prima e dopo.

### Finding
- **R-914-1 BASSA** (solo report, regola 3 di reports/lavoro_parallelo.md): i verdetti finali del bot sulle PR entrate da main non sono in stato_progetto.
  - **#434** (head 4b17b75d): V-1 BASSA, tre copie del piano allineate a mano e lo script del PDF non è nel repo; V-2 COSMETICA, la versione per Luca non avvisa che manca ancora il controllo dell'esperto.
  - **#428** (01c5a727): V-2 COSMETICA, il docstring non dichiara gli import fatti in `__main__`. V-1 è superata, perché il report si è riscritto.
  - **#422** (d72ab894): V-1 e V-2 COSMETICHE (`soglia_della_parola` rilegge `GAS_ASCOLTO_MODELLO`; log «file non caricato» fuorviante).
  - Inoltre `reports/stato_progetto.md:21` e `reports/stato_progetto.md:399` dicono ancora «non mergiata» per #428 e #422, mergiate il 30-11.
  - È un difetto che c'era già su main, non introdotto da questo merge, ma va portato qui.
- **R-914-2 COSMETICA**:
  - `reports/stato_progetto.md:9` cita solo il primo merge (4c6b6589 in af5e76a2): va aggiunto 79ac26b0.
  - Il §2 dell'handoff va ricalcolato sulla nuova base. L'elenco dei file è lo stesso (18 file, verificato: check_handoff resta verde); cambiano i conteggi, da +1554/−596 a +1653/−192.
  - Nei verdetti #890 e #891 incollati nell'handoff, le righe citate di gas.py sono quelle del commit revisionato: ora sono spostate di +4.

### Cosa NON ho verificato
- **Suite pytest (pytest_merge2.txt) non conclusa** quando ho chiuso la review (00:17 UTC): ferma all'11% circa dentro i test hooks/gate, 0 «F» fino a lì, nessuna riga EXIT. Come chiesto non l'ho rilanciata; va letto l'esito prima del commit (`grep "^=== RIEPILOGO\|^EXIT"`).
- Non ho ri-revisionato nel merito il codice di main (voce, esecutore, cassetta): è già passato dalle review #888-VI…#913-MB e dal bot. Ho verificato solo che arrivi identico e come interagisce con le firme.
- Il comportamento sul Mac e sul VPS non è verificato.

### Memoria del revisore
- Riga `#914-MERGE` e una lezione nuova scritte in /home/user/Gas/.claude/agents/memoria_revisore.md, **fuori dallo stage** (il file risulta modificato e non in stage; hash dello stage invariato).
- Come chiesto: non ho committato, non ho creato `.claude/.review_ok` (quello presente è del 30-11, residuo, e il gate lo rifiuta) e non ho lanciato commit_memoria_revisore.sh.
- Sonda usata: /tmp/claude-0/-home-user-Gas/16f9e0da-27ed-55e3-a7eb-e49dca6663b0/scratchpad/rev914/probe/sonda_clear.py

## §5 DELTA TEST DEL MOTORE

- Kernel (`tests/test_unit_kernel.py`), dopo il ricontrollo: **1229 PASS / 0 FAIL** in locale (uscita 0). Nella CI
  ci sono 2 test in più: `T13-atteso` gira solo con `GAS_TEST_SANDBOX_OS_ATTESO=1`, che la CI imposta, e `T30e`
  in locale viene saltato perché il modello di embedding non c'è. Per questo prima del ricontrollo la CI contava
  1226 e il locale 1224: la differenza è dell'ambiente, non del codice.
- Prova di mutazione del ricontrollo: con il codice di PRIMA e i test nuovi, **1222 PASS / 4 FAIL** (T78v sul testo,
  T78z sull'orologio, T78ab, T78ac); con i quattro difetti segnalati dal revisore #890 reintrodotti, **1225 PASS /
  4 FAIL** (T78v su «azzerata», T78af, T78ag, T78ah). In entrambi i casi falliscono esattamente i controlli nuovi.
- Nuovi test della sessione: T78v–T78x, T78y, T78z, T78ab–T78ah; `test_telefono_spegni_off_riuscito_ma_ancora_nostro_e_parziale`
  (fallisce sulla versione precedente di `telefono.sh`).
- Pytest sul set del CI, in locale: **4340 passed, 2 skipped** sul 1° merge; **4486 passed, 2 skipped** sul 2° merge
  (in più le suite di main, esecutore compreso). Kernel sul 2° merge: 1229 PASS / 0 FAIL. In CI su `783332f8`:
  `unit-suite` verde, kernel 1231 PASS / 0 FAIL.

## §6 STATO CI

Ultimo esito completo, sul commit `783332f8` (dopo il ricontrollo): `unit-suite` success (kernel 1231 PASS / 0 FAIL e tutte
le suite pytest), `handoff-check` success, `verifica-bot` neutral. Il 2° merge di main e questo dossier fanno ripartire
la CI: lo stato vivo è sulla pagina della PR, che è la fonte da controllare prima del merge.

## §7 RISERVE APERTE

Chiuse dal ricontrollo: V-1 del bot su `8c0203b9` (orologio), V-2 della verifica esterna (migrazione), V-2 del bot
su `dc7ac79f` (tetto alla prima compressione); R-875-2 resa innocua (al più una notifica doppia, con il testo vero).

Ancora aperte:
- **R-876-2 (BASSA, esisteva prima).** Un testo di operatore o di sottofondo che contiene il tag esatto può
  spegnere la notifica dell'esito. Mai riesecuzione. Il fix vero richiede un marcatore strutturale nei messaggi.
- **V-1 del bot su `1207b3ef` (BASSA, esisteva prima).** I riepiloghi di compressione scritti prima di questa PR
  non neutralizzano il tag citato da un output di tool: può spegnere una notifica. Mai riesecuzione.
- **V-2 del bot su `8c0203b9` e R-868-3 (BASSA e COSMETICHE).** Il lock della scheda non ha limite di tempo:
  `scheda --forza` aspetta quanto il server se iCloud è bloccato. Un OSError fuori dal try interno di `_aggiorna`
  viene detto «blocco non disponibile». `telefono.sh` dice «Tailscale è spento» anche con NeedsLogin.
- **V-2 del bot su `cf544ad6` (COSMETICA).** Controllo della password delle copie ridondante; docstring impreciso.
- **Residuo voce 9 (bot #281 V-1 e V-2).** Test mancanti per rifiuto, firma non riconosciuta, hash non integro,
  DB degradato; lettura doppia del DB in `recupera_esito_firma`.
- **R-864-7**: esito della scheda non visibile in dashboard.
- **R-854-2**: il log del server non ruota ancora (riavvio a un minuto già fatto).
- **Non verificato sul Mac**: flock su APFS, launchd con `ThrottleInterval` 60, `tailscale serve off` vero,
  apertura del PDF cifrato su iPhone.

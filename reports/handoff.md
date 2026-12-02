# HANDOFF — Dossier di fine sessione

Sessione: ramo `claude/nifty-galileo-3k7kbm`, ripartito da main `3c720957` dopo il merge della PR #423 (2 dicembre).
Fetta piccola, chiesta dall'operatore: l'immagine del CRM sull'icona della Scrivania e sull'icona del telefono.

## §0 DECISIONI UMANE RICHIESTE

1. **Merge della PR.** La PR tocca `scripts/crm/`, che il bot conta nella sua macchina: il check `verifica-bot` dà
   `neutral` e il merge lo decide l'operatore («mergia»).
2. **Dopo il merge, sul Mac:** `cd ~/Gas && git pull && source .venv/bin/activate && bash scripts/crm/installa.sh`
   (rimette il collegamento «CRM Gas» con l'immagine). Sull'iPhone: se avevi già aggiunto la dashboard alla schermata
   Home, toglila e aggiungila di nuovo, per prendere l'icona nuova.

## §1 SCOPE & ESITO FETTE

1. **Icona sulla Scrivania del Mac.** `installa.sh`, dopo aver scritto `CRM Gas.webloc`, ci mette sopra
   `scripts/crm/icona_crm.png` con `osascript` (JXA: NSImage e NSWorkspace). Se macOS non la accetta, avvisa e
   continua: l'icona resta grigia, il CRM funziona. FATTA, non provata su un Mac.
2. **Icona del telefono.** Il server serve `/apple-touch-icon.png` (180×180, come gli altri file statici) e la pagina
   lo dichiara, con il nome «Gas CRM». FATTA, non provata su un iPhone.
3. **Immagini**: generate dal simbolo che il CRM usa già (`modules/crm/web/favicon.svg`), nessun disegno nuovo.
4. **Guida** (`reports/crm/guida.md`): un paragrafo sull'icona, con il modo manuale se resta grigia.

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md   |   3 +
 modules/crm/server.py                |   2 +
 modules/crm/web/apple-touch-icon.png | Bin 0 -> 9655 bytes
 modules/crm/web/index.html           |   2 +
 reports/crm/guida.md                 |   2 +
 reports/diff_sessione.md             |  15 +-
 reports/handoff.md                   | 289 ++++++++++++++++++++---------------
 reports/stato_progetto.md            |   1 +
 reports/ultimo_report.md             |  28 ++--
 scripts/crm/icona_crm.png            | Bin 0 -> 241341 bytes
 scripts/crm/installa.sh              |  13 ++
 tests/test_unit_crm.py               |  39 +++++
 12 files changed, 250 insertions(+), 144 deletions(-)
```

## §3 GIT LOG --ONELINE (sessione)

```
5dc5d740 docs(fine-task): icona del CRM — report, stato e dossier con i verdetti #919-CRM e #920-CRM
ef8ed156 chore(revisore): memoria review #920 — APPROVATO CON RISERVE
747a76ff feat(crm): immagine del CRM sull'icona della Scrivania e sull'icona del telefono
```

## §4 VERDETTO DEL REVISORE (per commit motore)

Review #919-CRM,#920-CRM (APPROVATO CON RISERVE), sul diff staged prima del commit: la prima sul diff completo, la seconda sul delta che risponde alle sue riserve. Verdetti integrali:

### Review #919-CRM

## VERDETTO: APPROVATO CON RISERVE

Review #919-CRM, 2026-12-02. Diff STAGED sul ramo claude/nifty-galileo-3k7kbm, sopra origin/main 3c720957: 7 file, +55 righe e due PNG. Lo sha256 dello stage, calcolato con scripts/hash_diff_staged.sh, è `dd6b4fffda29fd536595fc05ef7789e0798fa358e4a4da719bc25cf1486546a7` sia all'inizio sia alla fine. Il working tree coincide con l'indice. Letture obbligatorie fatte: CLAUDE.md §5, reports/stato_progetto.md (le parti sul CRM) e la memoria del revisore.

**Elementi del diff esaminati**

- `scripts/crm/installa.sh:146` — chiama `osascript -l JavaScript -` passando `"$QUI/icona_crm.png"` e `"$ICONA"`; il programma JXA arriva da un heredoc quotato ed è racchiuso in `if ! …; then`.
  - Rischio: fermare l'installazione o cambiare gli esiti già provati.
  - Il blocco sta dopo `DA_PULIRE=no` (`scripts/crm/installa.sh:130`), dopo il reset dei trap INT e TERM (`scripts/crm/installa.sh:129`) e dopo la definizione di `ICONA` (`scripts/crm/installa.sh:133`). Il trap EXIT, con DA_PULIRE=no, non fa nulla. Dentro `if !` un fallimento non attiva `set -e` e `-u` non scatta.
  - Prove: con osascript che fallisce e con osascript assente (exit 127) il risultato è rc 0, l'avviso esce su stderr e lo script continua. Ho provato il blocco con `dash` e con `bash --posix`. Usa solo `if !` e un heredoc quotato, quindi è compatibile con bash 3.2.
  - Esito: **ok**.
- `scripts/crm/installa.sh:146` — come arrivano gli argomenti e se passano segreti.
  - Prova a mano: copia dell'indice, cartella «Mio Gas con spazi» e un osascript finto che stampa un argomento per riga. Risultato: `argc=5`, i due percorsi arrivano interi (anche «CRM Gas.webloc») e lo stdin è esattamente il JXA.
  - Token: installa.sh non lo mette mai nel proprio ambiente, perché lo legge solo il python lanciato con `env -i` (`scripts/crm/installa.sh:44`). osascript eredita solo l'ambiente di chi lancia lo script, come facevano già curl e launchctl: non è un'esposizione nuova. Nessun file nuovo contiene il token.
  - Esito: **ok**.
- `modules/crm/server.py:58` — la rotta `/apple-touch-icon.png` è stata aggiunta alla mappa fissa `STATICI`.
  - Rischio: aprire altri file o perdere le intestazioni di sicurezza.
  - Il controllo dell'Host viene prima degli statici (`modules/crm/server.py:609`). `_statico` (`modules/crm/server.py:634`) legge solo `WEB_DIR / nome` da una mappa fissa e applica le stesse `_intestazioni_sicurezza`. La CSP non è cambiata (`modules/crm/server.py:60`) e `/../store.py` risponde ancora 404. L'icona è servita senza login ma non contiene dati.
  - Esito: **ok**.
- `modules/crm/web/index.html:9` e `modules/crm/web/index.html:10` — aggiungono il link `apple-touch-icon` e il titolo `apple-mobile-web-app-title`. Il link è di stessa origine, quindi la CSP con `img-src 'self'` lo permette. Esito: **ok**.
- `tests/test_unit_crm.py:2786` — l'osascript finto registra `echo "osascript $*"`.
  - Rischio: il test non vede i confini fra gli argomenti.
  - Mutante: ho tolto le virgolette a `$ICONA` e i test di installa danno ancora 18 passed. Il mutante **sopravvive**, perché l'asserzione a `tests/test_unit_crm.py:2875` riunisce le parole con lo stesso spazio.
  - Esito: **riserva** (R-919CRM-1).
- `tests/test_unit_crm.py:629` e `tests/test_unit_crm.py:2883` — test nuovi per la rotta del telefono e per l'immagine che macOS non accetta. Mutanti uccisi: rotta tolta, tipo sbagliato, link tolto dalla pagina, PNG da 1024 al posto di quello da 180, installa senza `if`, argomenti invertiti. Esito: **ok**.
- I due PNG:
  - Chunk presenti solo IHDR, IDAT e IEND: nessun tEXt, iTXt o eXIf, quindi nessun metadato di Chromium, percorso o nome utente.
  - `modules/crm/web/apple-touch-icon.png` è 180×180 con colortype 2, cioè opaco come serve a iOS. `scripts/crm/icona_crm.png` è 1024×1024 RGBA.
  - A vista entrambi corrispondono a `modules/crm/web/favicon.svg`.
  - Esito: **ok**.

**Lo script JXA (punto b).** Non posso provarlo qui perché non ho un Mac. Per quanto si può giudicare senza eseguirlo, l'uso delle API è corretto:
- `ObjC.import('AppKit')` è il modo standard di caricare AppKit.
- I metodi senza argomenti si scrivono come proprietà (`alloc`, `sharedWorkspace`).
- `setIcon:forFile:options:` nel bridge diventa `setIconForFileOptions` e restituisce un BOOL; `initWithContentsOfFile` è giusto.
- `isNil()` è il metodo del wrapper JXA.
- Con il programma da stdin (`-`), gli argomenti che seguono arrivano a `run(argv)`.

Rischio residuo: al peggio l'icona resta grigia, compare l'avviso e l'installazione termina con rc 0.

**Finding per severità**

- ALTA: nessuno.
- MEDIA: nessuno.
- **R-919CRM-1, BASSA (test).** Il finto `osascript` registra `$*` (`tests/test_unit_crm.py:2786`), quindi la garanzia del punto (a) sui percorsi con spazi non è bloccata da un test: il mutante senza virgolette sopravvive. Oggi il codice è corretto (la prova a mano dà argc=5). Correzione: far stampare al finto un argomento per riga (`printf '[%s]\n' "$@"`) oppure controllare che `$#` sia 5, e ripetere l'asserzione con una cartella di Gas che contiene spazi.
- COSMETICHE:
  1. `>/dev/null 2>&1` (`scripts/crm/installa.sh:146`) butta via il motivo del fallimento: l'avviso non dice se l'immagine non si legge, se l'icona non si imposta o se manca osascript.
  2. L'intestazione del passo 5 (`scripts/crm/installa.sh:12`) non nomina l'immagine.
  3. Il PNG non è nel ciclo delle intestazioni di `tests/test_unit_crm.py:612`: le intestazioni sono garantite solo perché usa lo stesso `_statico`.
  4. `reports/crm/guida.md:29` non dice che chi ha già il CRM sulla schermata Home del telefono deve toglierlo e aggiungerlo di nuovo, perché iOS non aggiorna l'icona.
  5. Nomi diversi: «Gas CRM» (`modules/crm/web/index.html:10`), «CRM Gas» sulla Scrivania, «Gas · CRM» nel titolo.
  6. L'immagine da 1024 non ha il margine delle icone macOS recenti e pesa 241 KB, quando un 512 basterebbe.

**Coerenza col progetto.** Non tocca il motore, `_get_window`, il tetto di 10 iterazioni, il tetto di 8k né i guardrail. Nessuna simulazione di tool e nessuno slicing della history. Segue «robustezza > potenza»: un fallimento dell'icona non blocca nulla e un modo manuale è documentato. La CSP non è indebolita.

**Prove mie.** Suite `tests/test_unit_crm.py`: 226 passed. Le mutazioni le ho fatte su una copia dell'indice esportata con `git checkout-index` in una cartella a parte, poi cancellata; il repo non è stato toccato.

**Rischi esplicitamente esclusi (non verificati)**
- JXA su un macOS vero, cioè se Finder mostra davvero l'icona sul .webloc: qui non c'è un Mac.
- bash 3.2 vero: ho usato dash e `bash --posix` come approssimazione.
- Il comportamento di iOS con «Aggiungi alla schermata Home» via Tailscale.
- Il permesso Scrivania di macOS e osascript lanciato via SSH senza sessione grafica.
- osascript non ha un timeout. Se si bloccasse, il CRM resterebbe comunque installato (il servizio è già provato e Ctrl+C non lo toglie). Il rischio è basso perché non ci sono Apple Events né finestre di permesso.

**Memoria.** Ho aggiunto in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md` la riga `#919-CRM — 2026-12-02 — APPROVATO CON RISERVE — …` e una lezione nuova: un comando finto che registra `"$*"` non prova i confini degli argomenti. Il file è FUORI stage (il conteggio di memoria_revisore fra i file staged è 0). Ho usato il suffisso -CRM perché #919-MV esiste già sul ramo mani-voce-firma e #919 senza suffisso non c'è su main né sui 20 rami più recenti. Come richiesto non ho committato, non ho creato `.claude/.review_ok` e non ho lanciato `commit_memoria_revisore.sh`.

### Review #920-CRM

## VERDETTO: APPROVATO CON RISERVE

Review #920-CRM. È il delta rispetto al #919-CRM. Diff staged sul ramo claude/nifty-galileo-3k7kbm, sopra origin/main 3c720957: 7 file, +58 righe e due PNG. Lo sha256 è 7285839b4a7aeb5d72b5e1acef9ca725cac382c7b26b37bc4341813979e041c4: l'ho ricalcolato prima e dopo la review ed è uguale.

Letture fatte prima della review: CLAUDE.md (sezioni 1, 5, 8 e 10), reports/stato_progetto.md (le parti sul CRM) e la memoria del revisore (la lezione #919 sul finto che registra `"$*"`).

**Il delta è solo quello dichiarato (provato).** Ho preso un indice di prova e ci ho rimesso i 3 blob precedenti, ritrovati tra gli oggetti non raggiungibili: d5037f1a per tests/test_unit_crm.py, efbb060e per modules/crm/web/index.html, 21fa89d1 per reports/crm/guida.md. Il suo hash è dd6b4fffda29…, cioè esattamente il diff del #919. Quindi server.py, installa.sh e i due PNG non sono cambiati. Il delta contiene solo le tre modifiche annunciate.

### Elementi esaminati
1. `tests/test_unit_crm.py:2787` — il finto `osascript` ora scrive una riga per ogni argomento. Rischi esaminati:
   - Virgolette dentro la stringa Python sotto `#!/bin/bash`: ho generato il finto dal sorgente e il file è `printf 'osascript-arg[%s]\n' "$@" >> "$REGISTRO"; cat > /dev/null; [ "${OSASCRIPT:-ok}" = ok ]`. La sintassi passa sia in bash sia in dash.
   - Argomenti difficili, provati a mano: spazi, `%s`, `\n` letterale, argomento vuoto, `]` interno. Escono tutti interi, una riga ciascuno, perché con `%s` printf non interpreta il contenuto. Con `OSASCRIPT=ko` l'uscita è rc=1.
   - Esito: ok.
2. `tests/test_unit_crm.py:2877` — prende dal registro solo le righe che iniziano con `osascript-arg[`. Rischi esaminati:
   - Righe di altri comandi: nessun altro finto scrive quel prefisso (usano `launchctl `, `plutil `, `sleep `, `bootout-plist`).
   - Registro vecchio: `registro.txt` è nuovo per ogni test (dentro `tmp_path`).
   - La variabile `r` della lista ombreggia il risultato `r` del processo. Python 3 dà alla lista un ambito suo, quindi `r.stderr` alla `tests/test_unit_crm.py:2880` legge ancora il risultato del processo: il test passa, se no darebbe AttributeError.
   - Esito: ok, con una nota cosmetica.
3. `tests/test_unit_crm.py:2878` — confronto della lista esatta degli argomenti. È più severo di prima: una seconda chiamata o un ordine diverso fanno fallire il test, ed è quello che si vuole, non fragilità. Funziona anche se la cartella temporanea contiene spazi, perché il percorso atteso è costruito dallo stesso `gas` e `casa`. Esito: ok.
4. `modules/crm/web/index.html:10` — il titolo per la schermata Home diventa «CRM Gas», come il file sulla Scrivania (`scripts/crm/spegni.sh:8` toglie proprio «CRM Gas.webloc»). Nessun test controlla il titolo, ma è solo testo. Esito: ok (chiude la cosmetica 5).
5. `reports/crm/guida.md:29` — aggiunta la frase «toglila e aggiungila di nuovo: iOS non aggiorna l'icona da solo», che corrisponde al comportamento noto delle icone salvate sulla schermata Home. Esito: ok (chiude la cosmetica 4).
6. Contesto: `scripts/crm/installa.sh:146` (nel diff, non cambiato in questo delta) e `tests/test_unit_crm.py:2806` (`_gas_crm_finto`, cartella predefinita `nome="Gas"`).

### Prove eseguite
- Suite CRM su una copia dell'indice (fatta con `git checkout-index`): **226 passed**.
- Mutanti di `scripts/crm/installa.sh`, provati coi test che riguardano installa e icona:
  - `$ICONA` senza virgolette: **ucciso** (1 failed). R-919CRM-1 è chiusa nel suo meccanismo.
  - Una chiamata `osascript` in più: **ucciso** (2 failed).
  - Ordine degli argomenti invertito: **ucciso**.
  - Senza `-` (lettura dello script da stdin): **ucciso**.
  - `$QUI/icona_crm.png` senza virgolette: **SOPRAVVIVE** (21 passed). Vedi R-920CRM-1.
- Ho rimesso `test_installa_crm_arriva_in_fondo` con `nome="Mio Gas con spazi"`: col codice giusto dà 1 passed, col mutante su `$QUI` dà 1 failed. La copia è stata ripristinata. Il repo è intatto: lo stage non è cambiato e l'unico file non in stage è la memoria.

### Finding per gravità
- ALTA: nessuno.
- MEDIA: nessuno.
- **R-920CRM-1 BASSA**: il primo percorso (`"$QUI/icona_crm.png"`, `scripts/crm/installa.sh:146`) non è mai provato con spazi. Il test usa la cartella finta «Gas» (`tests/test_unit_crm.py:2806`), quindi se si tolgono le virgolette lì il test resta verde.
  - Effetto reale se la cartella di Gas avesse spazi: niente crash. JXA riceve un percorso spezzato, l'immagine risulta illeggibile e compare l'avviso «resta grigia»; l'installazione finisce lo stesso.
  - Correzione provata (una parola): `_gas_crm_finto(tmp_path, nome="Mio Gas con spazi")` in `test_installa_crm_arriva_in_fondo` (`tests/test_unit_crm.py:2864`).
- **COSMETICHE**:
  - (a) Alla `tests/test_unit_crm.py:2877` la variabile `r` della lista ha lo stesso nome del risultato `r` del processo: meglio `x` o `riga`.
  - (b) Restano aperte le 3 cosmetiche del #919: il motivo del fallimento finisce in /dev/null, l'intestazione del passo 5 non è aggiornata, il PNG non è nel ciclo delle intestazioni.
  - Le cosmetiche 4 e 5 del #919 sono chiuse.

### Cosa non ho verificato e perché
- Il JXA (`NSWorkspace setIcon`) su un macOS vero e `/bin/bash` 3.2 del Mac: qui non si possono riprodurre. Il riuso del formato di printf è POSIX ed esiste anche in bash 3.2, ma non l'ho eseguito lì.
- Il comportamento di iOS: che usi il titolo «CRM Gas» e non aggiorni da solo un'icona già aggiunta. Non si può provare senza un iPhone.
- Le suite fuori da `tests/test_unit_crm.py`: il delta tocca solo quel test, una pagina HTML e la guida, quindi il motore (gas.py, brains/) non è coinvolto.
- Antipattern: nessuna modifica alla history, a `_get_window()`, al limite di 10 iterazioni, al tetto di 8k caratteri o ai provider. Nessuna simulazione di output dei tool nel motore: il finto `osascript` è un doppione da test, dichiarato e legittimo.

### Memoria del revisore
Nel file /home/user/Gas/.claude/agents/memoria_revisore.md, fuori dallo stage come richiesto:
- Aggiunta la riga `#920-CRM — 2026-12-02 — APPROVATO CON RISERVE — …`. #920 non era usato né sul ramo né su origin/main.
- Corretta la lezione del 2026-12-02 sul finto che registra `"$*"`: non basta scrivere un argomento per riga, anche OGNI percorso passato nel test deve contenere davvero uno spazio, se no il mutante senza virgolette su quel percorso sopravvive.

Non ho committato, non ho creato `.claude/.review_ok` e non ho lanciato `commit_memoria_revisore.sh`.

## §5 DELTA TEST DEL MOTORE

- `tests/test_unit_crm.py`: **226 passed** (prima 223: +3 test nuovi, più un controllo in `test_installa_crm_arriva_in_fondo`).
- Prova di mutazione: con `installa.sh` di prima falliscono 2 test (la chiamata a `osascript` e l'avviso se fallisce);
  con `server.py` di prima fallisce `test_server_icona_del_telefono`.
- Kernel non toccato da questa fetta.

## §6 STATO CI

Al momento della scrittura la CI di questo commit non è ancora partita: lo stato vivo è sulla pagina della PR.

## §7 RISERVE APERTE

- **Non provato sul Mac:** lo script JXA che mette l'immagine sull'icona. Al peggio l'icona resta grigia, con un
  avviso; il modo manuale è nella guida.
- **Non provato sull'iPhone:** l'icona di «Aggiungi alla schermata Home».
- **R-920CRM-1 (BASSA, test):** il percorso dell'immagine non è provato con una cartella di Gas che contiene spazi
  (il codice ha le virgolette; senza, l'icona resterebbe grigia con l'avviso). Correzione: in
  `test_installa_crm_arriva_in_fondo` usare `_gas_crm_finto(tmp_path, nome="Mio Gas con spazi")`.
- **Cosmetiche #919/#920:** il motivo del fallimento di `osascript` va in /dev/null; l'intestazione del passo 5 di
  `installa.sh` non nomina l'immagine; il PNG non è nel ciclo delle intestazioni del test del server; nel test la
  variabile `r` della lista ombreggia il risultato del processo.
- Restano le riserve della PR #423 in `reports/stato_progetto.md`.

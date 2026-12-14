# Backup cifrato di Gas su iCloud Drive (roadmap R4)

> Deciso dall'operatore il 19 ottobre 2026; costruito il 10 dicembre 2026 (sotto-chat di M1).
> Codice: `modules/backup/cifrato.py`; comandi: `python gas.py backup cifrato` e `python gas.py backup ripristina`.

## Cosa fa

- Mette in un'**immagine disco cifrata AES-256** (strumento standard del Mac: `hdiutil`) tre file, più un quarto se c'è:
  - `.gas_memory.db`: la memoria (diario e rubrica), copiata in modo coerente anche se Gas sta scrivendo;
  - `.env`: il file delle chiavi;
  - `.gas_history.json`: la cronologia delle conversazioni;
  - `gas_regole.md`: le tue regole fisse, solo se le hai scritte (dall'11 dicembre).
- L'immagine va su **iCloud Drive**, nella cartella «Gas (copie cifrate)». Il nome è `gas-AAAAMMGG-HHMMSS.dmg`. Si tengono le ultime 14 copie.
- La **password** si legge dal **Portachiavi** del Mac e passa a `hdiutil` senza comparire mai negli argomenti, a schermo o nei log.
- Niente Mac (Linux, server): il backup cifrato non parte e non fa mai una copia in chiaro.
- Il vecchio `python gas.py backup` (copia della sola memoria, non cifrata) resta com'era.

## Una volta sola: la password

1. Scegli una password lunga (almeno 12 caratteri, meglio 20), **solo lettere senza accenti, numeri e segni come - _ . !** (niente è, à, ù, €, °, §: il Portachiavi le darebbe a Gas in una forma diversa e la password vera non aprirebbe più le copie). Non usarne una fatta solo di cifre e lettere da a a f: si confonde con quella forma. In tutti e due i casi Gas rifiuta la password e non fa il backup. Deve essere **diversa** da tutte le altre di Gas (per esempio da quella della scheda clienti del CRM). **Salvala prima nel tuo gestore di password**: senza di lei le copie su iCloud non si aprono più, e la voce del Portachiavi resta solo su questo Mac.
2. Mettila nel Portachiavi. Il comando te la chiede due volte, così non finisce nella cronologia del terminale:

```bash
security add-generic-password -a "$USER" -s gas-backup-cifrato -w
```

3. Controlla che ci sia (non stampa la password):

```bash
security find-generic-password -a "$USER" -s gas-backup-cifrato >/dev/null && echo "password presente"
```

## Fare un backup (a mano)

```bash
cd ~/Gas && source .venv/bin/activate
```

```bash
python gas.py backup cifrato
```

Risposta attesa: `[OK] backup cifrato: …/Gas (copie cifrate)/gas-…dmg — salvati .gas_memory.db, .env, .gas_history.json` (più `, gas_regole.md` se hai scritto le regole fisse).
Se macOS chiede se `security` può leggere la voce del Portachiavi, rispondi «Consenti sempre» solo se il comando l'hai lanciato tu.

Altra cartella al posto di iCloud Drive, e numero di copie da tenere, nel `.env`:

```bash
GAS_BACKUP_CIFRATO_DIR=/Volumes/DiscoEsterno/Gas
GAS_BACKUP_CIFRATO_KEEP=14
```

## Prova obbligatoria dopo il primo backup: la password del gestore apre la copia

È l'unica prova che conta se un giorno perdi il Mac.

1. Nel Finder apri iCloud Drive → «Gas (copie cifrate)» e fai doppio clic sull'ultimo file `gas-….dmg`.
2. Quando macOS chiede la password, **incolla quella presa dal gestore di password** (non scegliere «Ricorda la password»).
3. Deve aprirsi un disco «Gas backup» con dentro `.gas_memory.db`, `.env`, `.gas_history.json` (sono file nascosti: nel Finder premi Cmd+Maiusc+punto per vederli) e `gas_regole.md`, se hai scritto le regole fisse.
4. Espelli il disco.

Se la password non apre il file, fermati e dimmelo: le copie non sarebbero recuperabili da un altro Mac.

## Ripristino sullo stesso Mac

Il ripristino non tocca mai i file di Gas: li mette in una **cartella nuova** nella tua cartella Inizio (`~`), fuori da Scrivania e Documenti, che iCloud può sincronizzare. Se vuoi un'altra cartella, scrivila dopo il nome del `.dmg`, ma **mai dentro iCloud Drive, Scrivania o Documenti**: i file ripristinati sono in chiaro e finirebbero su iCloud. Dal 10 dicembre Gas si rifiuta da solo se gliene indichi una. Se il ripristino si ferma a metà, Gas toglie la cartella che aveva creato (e quelle sopra create al volo, tutte con permessi 0700), così non restano file in chiaro a metà.

Gas apre solo copie cifrate: se l'immagine non è cifrata risponde `l'immagine non è cifrata … non la ripristino`. In quel caso non aprirla a mano: qualcuno può averla sostituita nel tuo iCloud. Se invece risponde che nell'immagine ci sono collegamenti, quella copia non l'ha fatta Gas ma qualcuno che conosce la password e entra nel tuo iCloud. Con la password apre anche **tutte le copie vecchie**, quindi:
1. non usare quella copia;
2. cambia le chiavi che stanno nel `.env` (token di Telegram, chiavi delle API) e la password dell'ID Apple;
3. considera esposti la memoria di Gas e i dati dei clienti che contiene;
4. scegli una password nuova per le copie (gestore e Portachiavi, sezione «Una volta sola»; nel gestore tieni anche la vecchia, che apre le copie già fatte) e fai subito un backup nuovo.

```bash
python gas.py backup ripristina ~/Library/Mobile\ Documents/com~apple~CloudDocs/Gas\ \(copie\ cifrate\)/gas-AAAAMMGG-HHMMSS.dmg
```

Risposta attesa: `[OK] ripristinati … in una cartella nuova: ~/Gas-ripristino-…`.
Per usare davvero i file ripristinati: ferma Gas (bot Telegram, voce, timer della notte), copia a mano i tre file nascosti da quella cartella in `~/Gas`, più `gas_regole.md` se c'è (le regole fisse), poi riavvia.

## Mac perso o rotto: come ripristinare su un Mac nuovo

1. Sul Mac nuovo accedi con il tuo ID Apple e aspetta che iCloud Drive mostri «Gas (copie cifrate)».
2. Riporta Gas sul Mac (clone del repo in `~/Gas` e ambiente virtuale, come la prima installazione).
3. Fai doppio clic sull'ultimo `gas-….dmg` e incolla la password dal gestore. **Se il Mac la apre senza chiederti la password, fermati**: quella copia non è cifrata e può essere stata sostituita; espellila e prova la copia precedente.
4. Con Gas fermo, copia i tre file nascosti dal disco «Gas backup» in `~/Gas`:

```bash
cp "/Volumes/Gas backup/.gas_memory.db" "/Volumes/Gas backup/.env" "/Volumes/Gas backup/.gas_history.json" ~/Gas/
```

Se hai le regole fisse, copia anche quelle:

```bash
cp "/Volumes/Gas backup/gas_regole.md" ~/Gas/
```

5. Espelli il disco, rimetti nel Portachiavi la STESSA password salvata nel gestore (sezione «Una volta sola», passo 2: non sceglierne una nuova) e avvia Gas.

## Il timer resta SPENTO

Per tua scelta nessun backup parte da solo. Se un giorno lo vuoi ogni notte, si fa con un LaunchAgent come quello della notte. **Non è installato.** Esempio da non usare finché non lo decidi:

```xml
<!-- ~/Library/LaunchAgents/com.gas.backup-cifrato.plist (NON installato) -->
<key>ProgramArguments</key>
<array><string>/Users/gas/Gas/.venv/bin/python</string><string>gas.py</string>
<string>backup</string><string>cifrato</string></array>
<key>WorkingDirectory</key><string>/Users/gas/Gas</string>
<key>StartCalendarInterval</key><dict><key>Hour</key><integer>4</integer><key>Minute</key><integer>17</integer></dict>
```

Attenzione: con il timer, macOS deve poter leggere il Portachiavi anche senza di te davanti («Consenti sempre» per `security`).

## Limiti

- Provato su un Mac vero in sviluppo solo il ripristino (2026-12-10, con `hdiutil` vero, `security` finto e password di prova, Portachiavi non toccato): immagine non cifrata rifiutata, collegamenti rifiutati, file scambiato durante la lettura della password ignorato. Il resto dei test usa `security` e `hdiutil` finti. La prima prova completa la fai tu: la «Prova obbligatoria» qui sopra. Fatta l'11 dicembre: primo backup vero col Portachiavi vero, aperto col doppio clic e la password del gestore. Lo stesso giorno il ripristino con `python gas.py backup ripristina` e il Portachiavi vero: riuscito, con `.env` e cronologia identici agli originali e la memoria integra. La memoria non è identica byte per byte perché la copia passa dall'API di backup di SQLite, ma ha le stesse righe.
- Mentre l'immagine si prepara, i file da salvare (anche `gas_regole.md`, se c'è) stanno per pochi secondi in chiaro in una cartella temporanea privata del Mac (permessi 0700, dentro la cartella di lavoro `gas-lavoro-<numero utente>`, l'unica dove Gas pulisce), che poi si cancella. Se il processo viene fermato con `kill` o dal timer (SIGTERM), la cartella si cancella lo stesso prima di uscire. Dopo un'interruzione davvero brusca (blackout, `kill -9`) restano lì: il backup o il ripristino dopo le toglie, se hanno più di un'ora. Le cartelle lasciate nella cartella temporanea dalle versioni prima del 10 dicembre (fuori da `gas-lavoro-…`) Gas non le tocca più: se ne vedi una `gas-backup-…` con dentro una cartella `dati`, cancellala a mano. Se Gas risponde che la cartella di lavoro «non è sicura», qualcuno ha creato `gas-lavoro-<numero>` al posto suo nella cartella temporanea: dimmelo prima di cancellarla.
- Chi ha il tuo Mac sbloccato può leggere la password dal Portachiavi: è la stessa protezione del `.env`.
- Le copie con una data nel futuro (orologio del Mac sbagliato) e quelle che il Mac non riesce a cancellare (es. segnate «Bloccata» nel Finder) restano nella cartella finché non le togli a mano. Il comando dice comunque [OK]: l'avviso sta solo in `gas_debug.log`.
- Se il backup si interrompe di colpo mentre copia su iCloud, resta un file nascosto `.gas-….dmg.tmp-…` (cifrato). Il backup dopo lo toglie da solo, se ha più di un'ora.

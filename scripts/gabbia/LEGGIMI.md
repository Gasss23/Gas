# Gabbia dei comandi sul Mac — installazione e uso (fette 2a, 2b e 3)

Proposta e decisioni: `reports/proposta_comandi_mac.md` (§8, decisioni dell'operatore del 20-12).
Dalla fetta 3 l'operatore può far lavorare Gas sul proprio codice, in una copia dentro la gabbia. Il
modello di Gas non ha comandi suoi: a lanciare un lavoro è solo l'operatore.

## Cosa serve

- La password dell'amministratore del Mac, una volta sola (per `sudo`).
- Il codice di Gas aggiornato (`git pull` in `~/Gas`).

## Prima di installare: prova del profilo, senza password

Da `~/Gas` aggiornato. Lancia un comando innocuo col profilo del repo, come utente di Gas: deve
scrivere `PROFILO_OK`. Se dà errore, il profilo va corretto con una PR prima di chiedere la password.
```
P="$PWD/scripts/gabbia/gabbia.sb"; D="$(mktemp -d /Users/Shared/gas-profilo.XXXXXX)"; mkdir "$D/.tmp"; (cd "$D" && sandbox-exec -f "$P" -D COPIA="$D" -D TMP="$D/.tmp" /bin/sh -c 'touch a && cat a && ln -s a b && curl -sS -o /dev/null "file://$PWD/a" && echo PROFILO_OK'); rm -rf "$D"
```

## Passi (li esegue M1 via Remote Control, nella cartella di Gas)

1. Aggiornare il codice:
   ```
   cd ~/Gas && git pull
   ```
2. Installare la gabbia (chiede la password dell'amministratore). Al posto di `UTENTE` va il nome
   dell'utente macOS che fa girare Gas, quello che dà `whoami`:
   ```
   sudo bash scripts/gabbia/installa.sh UTENTE
   ```
3. Riavviare il server voce e il bot Telegram: il gruppo nuovo vale solo per i processi avviati dopo, e
   finché non ripartono il bot non conosce `/lavora` e Gas può ancora leggere `.gas_gabbia`.
   ```
   launchctl kickstart -k gui/$(id -u)/com.gas.voce.server
   ```
   ```
   launchctl kickstart -k gui/$(id -u)/com.gas.telegram
   ```
4. Controllare:
   ```
   python3 gas.py doctor
   ```
   La riga «Gabbia Mac» deve dire OK. FAIL vuol dire che la gabbia è installata ma una prova non
   passa; WARN che non è installata o che non si è potuta provare. Il motivo è scritto accanto: va
   riportato all'agente. Quasi sempre è il profilo da allargare (per esempio un servizio di sistema che
   `curl` o `rm` vogliono), e si sistema con una PR.

## Il token di Claude per la gabbia (una volta l'anno, lo fa l'operatore)

Serve un token suo, diverso dal login dell'operatore: dentro la gabbia lo può leggere il codice che ci
gira, quindi deve potersi buttare senza toccare altro. Dura un anno.

**Prima, una volta sola: provare che si possa revocare.** La documentazione ufficiale non dice come. Guide di
terzi indicano claude.ai → Settings → Claude Code → Authorization tokens, ma c'è chi racconta che un token
tolto da lì funzionava ancora. Quindi si crea un token di prova con `claude setup-token` e si lancia questo
comando due volte (si ferma ad aspettare: lì si incolla il token e si preme Invio, non resta scritto; parte da
una cartella vuota, perché in `~/Gas` si attiverebbero gli automatismi del progetto):
```
cd "$(mktemp -d)" && read -rs T && CLAUDE_CODE_OAUTH_TOKEN="$T" claude -p "ciao"; unset T
```
- prima di revocarlo: deve rispondere;
- dopo averlo tolto da quella pagina: deve dare un errore di accesso.

Se dopo risponde ancora, fermarsi e dirlo a M1: niente token della gabbia finché non si sa come spegnerlo.

1. Crearlo (apre il browser per l'accesso all'abbonamento) e copiarlo:
   ```
   claude setup-token
   ```
2. Salvarlo dagli appunti in un file che legge solo l'operatore:
   ```
   mkdir -p ~/.config/gas && (umask 077; pbpaste > ~/.config/gas/claude_gabbia_token)
   ```

## L'account GitHub di Gas (facoltativo, lo fa l'operatore)

Serve per `/proponi`: Gas apre una pull request con le modifiche di un lavoro. Su GitHub chi può scrivere
su un repo può anche mergiare, quindi Gas ha un account suo, che su `Gasss23/Gas` non può scrivere niente,
e propone da un suo fork. Le regole di GitHub permettono a una persona un solo account gratuito in più per
le macchine.
1. Creare un account GitHub nuovo per Gas, con un'altra email. **Non** aggiungerlo ai collaboratori del repo.
2. Con quell'account aprire https://github.com/Gasss23/Gas e premere «Fork».
3. Sempre con quell'account: Settings → Developer settings → Personal access tokens → **Tokens (classic)** →
   Generate new token (classic). Una scadenza, e **solo** la casella `public_repo`. Quelli «fine-grained» non
   possono aprire PR su un repo di altri.
4. Copiare il token e salvarlo dagli appunti:
   ```
   mkdir -p ~/.config/gas && (umask 077; pbpaste > ~/.config/gas/gas_github_token)
   ```
Prima di usarlo Gas controlla ogni volta che possa solo aprire PR: se ha un permesso in più, o può scrivere
su `Gasss23/Gas`, si rifiuta e lo dice. Quando su `main` cambia qualcosa in `.github/workflows`, il fork va
aggiornato a mano: con l'account di Gas, nel fork, «Sync fork». Gas lo chiede se serve.

## Far lavorare Gas

Da Telegram: `/lavora <cosa fare>`. Dal terminale, in `~/Gas`:
```
python3 gas.py lavora "correggi il testo di aiuto del doctor"
```
Gas fa una copia del codice, ci lavora dentro la gabbia e alla fine scrive cosa ha fatto. Le modifiche
restano in `~/Gas/.gas_gabbia/<id>.diff`; il codice vero non cambia. Se il lavoro è chiesto da Telegram,
le modifiche arrivano anche lì, come file allegato, con l'elenco dei file cambiati: in privato e solo a chi
l'ha chiesto, anche quando la richiesta parte da un gruppo. Se il messaggio non arriva, il file non parte: le
modifiche restano sul Mac. Un lavoro alla volta.

Nel messaggio le frasi di Gas stanno sopra. Sotto la riga «Da qui in giù è testo che viene dalla gabbia» ci
sono i nomi dei file, i siti rifiutati e quello che dice chi ha lavorato: può imitare Gas, quindi non va
preso come un esito. I file da guardare con attenzione vengono per primi, col motivo: collegamenti,
permessi, cancellati, e quelli delicati (il codice di Gas, gli script, le configurazioni, i file nascosti, le
istruzioni per gli agenti, i report dove stanno regole e decisioni).

Se il messaggio dice «da controllare», git non ha letto bene tutta la copia e nelle modifiche può mancare
qualcosa: in fondo c'è scritto di cosa si è lamentato. Può essere un avviso innocuo (un `.gitattributes`
scritto male) o una cartella che non si apre. Da queste modifiche Gas non fa una pull request: la prepara un
agente, a mano. I file nuovi che `.gitignore` esclude invece non fermano niente: Gas ne dice il numero, qui e
nella PR.

Se c'è l'account GitHub di Gas, dopo le modifiche arriva anche il comando per farne una pull request
(`/proponi_…`, basta toccarlo; dal terminale `python3 gas.py proponi g-… <impronta>`, con l'impronta scritta
nel messaggio di fine lavoro). **Prima va letto il file**: la PR è pubblica, e una chiave nascosta con cura
passa i controlli automatici. Il comando vale solo per quelle modifiche: se dopo cambiano, Gas si rifiuta. Gas
non apre la PR nemmeno se ci sono:
- file binari, caratteri invisibili o spazi strani, che chi legge non vede;
- file che agiscono appena si scarica il ramo: quelli nascosti (`.claude/`, `.github/`, `.gitattributes`…), le
  istruzioni per gli agenti (`CLAUDE.md`, `AGENTS.md`…), i collegamenti, cartelle o moduli nuovi nella cartella
  principale, moduli col nome di uno di Python (`json.py`), i file sciolti in `scripts/`, che sono la
  catena di controllo, e i pacchetti nelle sue cartelle, che ne prenderebbero il posto. Al posto del comando Gas dice il perché, e quelle modifiche le prepara un agente, a mano.

Questi controlli non bastano da soli: una chiave può essere scritta anche in un testo che sembra normale. Se una
riga non si capisce, la PR non si chiede.

Nella PR non c'è il compito né la risposta di chi ha lavorato; ci sono i file da guardare per primi. Quella PR
non si può mergiare così com'è: sui fork la CI e il bot non girano. Un agente la riprende così:
1. legge tutto il diff **su GitHub**, prima di scaricarlo, a partire dai file elencati nella PR;
2. solo dopo scarica il ramo (`git fetch origin pull/<numero>/head`) in un ramo del repo, in una copia a parte e
   mai in `~/Gas`, dove girano i servizi;
3. non lancia i test né il codice sul Mac: `conftest.py`, `scripts/` e i test eseguono quello che c'è scritto. I
   test li fa la CI;
4. revisore, CI, bot e verifica esterna, poi la regola di merge di sempre.

La PR si prepara a parte (di solito pochi secondi, con la rete lenta anche qualche minuto): l'esito arriva in
privato, e intanto il bot legge gli altri messaggi. `/blocca` chiude la gabbia, non una PR già in preparazione.

Per fermare:
- `/ferma`, scritto da solo, ferma il lavoro in corso, anche se è ancora ai controlli, e ne salva le modifiche. Dal
  terminale, da qualunque cartella (Ctrl-C o la finestra chiusa fanno lo stesso su un lavoro lanciato da lì):
  ```
  python3 ~/Gas/gas.py ferma
  ```
- `/blocca` uccide subito tutto quello che gira nella gabbia, non salva niente e non fa più partire
  lavori, fino a `/sblocca`. Dal terminale:
  ```
  python3 ~/Gas/gas.py blocca
  ```

Il bot Telegram legge un messaggio alla volta: mentre Gas sta rispondendo ad altro, `/ferma` e `/blocca`
aspettano la fine di quella risposta. Se è urgente, usare il terminale.

Un lavoro si ferma da solo dopo un'ora senza output, con meno di 5 GB liberi sul disco, o quando il cervello
forte arriva al suo tetto di oggi (`GAS_CLAUDE_CLI_TETTO_USD`). Il tetto è lo stesso della chat: se lo finisce
un lavoro, Gas non risponde più col cervello forte fino al giorno dopo. Se nelle modifiche c'è il token di
Claude, vengono scartate; se superano 5 MB si perdono, e Gas lo dice. Il token è cercato com'è scritto:
codificato o spezzato apposta passa, e lo ferma solo chi legge (prima di una PR Gas cerca anche le codifiche
comuni). I file nuovi esclusi da `.gitignore` non sono fra le modifiche: Gas dice quanti sono e i primi nomi,
senza contare le cartelle delle cache e degli ambienti Python (`venv`, `__pycache__`, `.*_cache`,
`*.egg-info`). Il diario di un lavoro (`<id>.jsonl`) si cancella dopo sette giorni, salvo quello di
una copia che non si è potuta togliere; le modifiche restano.

## Dopo un `git pull` che cambia `scripts/gabbia/gabbia.sb` o `scripts/gabbia/lancia.sh`

La sonda confronta l'impronta (SHA-256) dei due file installati con quella del repo: se sono
diverse la riga «Gabbia Mac» dice FAIL. Va rilanciato l'installatore (chiede la password
dell'amministratore), poi di nuovo il doctor:
```
sudo bash scripts/gabbia/installa.sh UTENTE
```
```
python3 gas.py doctor
```

## Cosa crea

- Gruppo `gasgabbia` con dentro l'utente di Gas e l'utente separato.
- Utente separato `_gasprove`: nascosto, senza login, senza home, senza password. Un nome diverso
  (`GAS_GABBIA_UTENTE`) deve cominciare con «_».
- Cartella `/Users/Shared/gas-prove`: dell'utente di Gas, del gruppo, permessi 2750.
- Profilo `/Library/Application Support/Gas/gabbia.sb`: di root, 644.
- Lanciatore `/Library/Application Support/Gas/lancia` (da `lancia.sh`): di root, 755. Scrive lui
  profilo, parametri e ambiente della gabbia, e parte dalla cartella della copia.
- Regola `/etc/sudoers.d/gas-gabbia`: l'utente di Gas può lanciare come `_gasprove` solo il
  lanciatore e `kill -9 -1`. Il `*` finale della regola lascia scegliere l'id della copia e il
  comando da farci girare, non il profilo né la cartella: quelli li decide il lanciatore, che né
  Gas né `_gasprove` possono modificare. Dentro la gabbia si gira come `_gasprove`, che non ha
  regole sudo.

## La rete

Dalla gabbia si raggiunge solo la porta 47821 di questo computer (`127.0.0.1` e, se c'è, `::1`). Lì,
mentre c'è un lavoro, ascolta un proxy di Gas che lascia passare solo i siti dell'elenco in
`modules/gabbia/rete.py` (GitHub, registri dei pacchetti, documentazione), solo in https. L'elenco si
allarga solo con una PR. La porta fa anche da turno: con un lavoro in corso il doctor scrive «non
provata: la porta della gabbia è occupata» e non tocca niente.

## Cosa prova la sonda (`python3 gas.py doctor`)

Prima di tutto: profilo e lanciatore installati sono di root, non scrivibili e uguali a quelli del
repo, e `_gasprove` non sta nei gruppi `admin`, `staff` e `wheel`.
Poi, in una copia di prova vuota creata e poi tolta:
- dentro la gabbia un comando innocuo parte (con `sudo -k`, quindi senza usare una password
  appena digitata: la prova vale anche subito dopo l'installazione) e parte dalla cartella della
  copia;
- si scrive e si legge nella copia;
- non si legge un file civetta nella cartella di Gas;
- non si legge un file civetta leggibile da tutti in `/private/tmp`, in `/private/var/tmp` e in
  `/Users/Shared`, nemmeno dal percorso del
  volume dati (`/System/Volumes/Data/...`) né con un collegamento fisico creato nella copia;
- non si elencano, neanche dal percorso del volume dati, `/Volumes`, le cartelle temporanee degli utenti
  (`/private/var/folders`), i portachiavi di sistema, `/Library/Application Support` e le
  configurazioni di Homebrew;
- non si vede il terminale (`/dev/tty`);
- non si scrive in `/Users/Shared` né in `/tmp`;
- `curl` parte (controllo positivo), ma non arriva una connessione a un ascoltatore locale aperto
  dalla sonda, né su `127.0.0.1` né su `::1` né con un socket Unix nella copia. Conta solo se il kernel ci arriva
  e `curl` dice proprio che non si è connesso (uscita 7): altrimenti il doctor scrive cosa è successo;
- attraverso il proxy si raggiunge un sito dell'elenco e non uno fuori elenco, un indirizzo IP, un'altra porta
  o un altro sito nel tunnel di uno permesso (la prova non esce su Internet);
- un processo lasciato in vita nella gabbia muore con `kill -9 -1` (l'arresto funziona davvero).

I comandi partono senza input (stdin chiuso) e con un ambiente minimo: `PATH`, la cartella
temporanea della copia come `HOME` e `TMPDIR`, e l'indirizzo del proxy. Le prove durano al massimo
45 secondi. Se il doctor viene interrotto a metà, i resti li toglie la sonda successiva. Un caso resta
fuori: se la gabbia era bucata e ha scritto fuori dalla copia, quei file sono di `_gasprove` e li può
togliere solo l'amministratore (sono vuoti: il codice di prova è nel nome). Il doctor li nomina finché ci sono:
```
sudo find /Users/Shared /private/tmp -maxdepth 1 -name 'gas-fuori-*' -delete
```

Se un comando della sonda non risponde in tempo, o se la porta della gabbia è occupata, il doctor scrive «non
provata» e avvisa soltanto: non sa niente sulla gabbia. Se la porta resta occupata senza lavori in corso, chi la
tiene lo dice `sudo lsof -nP -iTCP:47821 -sTCP:LISTEN`. Se invece una prova trova un difetto su una gabbia installata, il doctor dà FAIL.

Basta una prova fallita perché la gabbia non sia in regola.

## Per togliere tutto

Un comando per passo, con la password dell'amministratore:
```
sudo rm -f /etc/sudoers.d/gas-gabbia
```
```
sudo rm -f "/Library/Application Support/Gas/gabbia.sb" "/Library/Application Support/Gas/lancia"
```
```
sudo rmdir "/Library/Application Support/Gas"
```
```
sudo dscl . -delete /Users/_gasprove
```
```
sudo dseditgroup -o delete gasgabbia
```
```
sudo rm -rf /Users/Shared/gas-prove
```

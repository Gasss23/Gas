# Gabbia dei comandi sul Mac — installazione (fette 2a e 2b)

Proposta e decisioni: `reports/proposta_comandi_mac.md` (§8, decisioni dell'operatore del 20-12).
Queste fette installano solo la gabbia e la prova: Gas non riceve ancora nessun comando.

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
3. Il gruppo nuovo vale per i processi avviati dopo. Riavviare i servizi di Gas che useranno la
   gabbia (per ora nessuno), poi controllare:
   ```
   python3 gas.py doctor
   ```
   La riga «Gabbia Mac» deve dire OK. FAIL vuol dire che la gabbia è installata ma una prova non
   passa; WARN che non è installata o che non si è potuta provare. Il motivo è scritto accanto: va
   riportato all'agente. Quasi sempre è il profilo da allargare (per esempio un servizio di sistema che
   `curl` o `rm` vogliono), e si sistema con una PR.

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

Dalla gabbia si raggiunge solo `127.0.0.1:47821`. Lì, mentre c'è un lavoro, ascolta un proxy di Gas
che lascia passare solo i siti dell'elenco in `modules/gabbia/rete.py` (GitHub, registri dei
pacchetti, documentazione), solo in https. L'elenco si allarga solo con una PR. La porta fa anche da
turno: con un lavoro in corso il doctor scrive «non provata: la porta della gabbia è occupata» e non
tocca niente.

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
- non si elencano `/Volumes`, i portachiavi di sistema, `/Library/Application Support` e le
  configurazioni di Homebrew;
- non si vede il terminale (`/dev/tty`);
- non si scrive in `/Users/Shared` né in `/tmp`;
- `curl` parte (controllo positivo), ma non arriva una connessione a un ascoltatore locale aperto
  dalla sonda;
- attraverso il proxy si raggiunge un sito dell'elenco e non uno fuori elenco (la prova non esce su
  Internet);
- un processo lasciato in vita nella gabbia muore con `kill -9 -1` (l'arresto funziona davvero).

I comandi partono senza input (stdin chiuso) e con un ambiente minimo: `PATH`, la cartella
temporanea della copia come `HOME` e `TMPDIR`, e l'indirizzo del proxy. Le prove durano al massimo
45 secondi. Se il doctor viene interrotto a metà, i resti li toglie la sonda successiva.

Se un comando della sonda non risponde in tempo il doctor scrive «non provata» e avvisa soltanto: non
sa niente sulla gabbia. Se invece una prova trova un difetto su una gabbia installata, il doctor dà FAIL.

Basta una prova fallita perché la gabbia risulti assente.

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

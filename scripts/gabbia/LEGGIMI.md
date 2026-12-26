# Gabbia dei comandi sul Mac — installazione (fetta 2a)

Proposta e decisioni: `reports/proposta_comandi_mac.md` (§8, decisioni dell'operatore del 20-12).
Questa fetta installa solo la gabbia e la prova: Gas non riceve ancora nessun comando.

## Cosa serve

- La password dell'amministratore del Mac, una volta sola (per `sudo`).
- Il codice di Gas aggiornato (`git pull` in `~/Gas`).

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
   La riga «Gabbia Mac» deve dire OK. Se dice WARN, il motivo è scritto accanto: va riportato
   all'agente. Quasi sempre è il profilo da allargare (per esempio un servizio di sistema che
   `curl` o `rm` vogliono), e si sistema con una PR.

## Dopo un `git pull` che cambia `scripts/gabbia/gabbia.sb`

La sonda confronta l'impronta (SHA-256) del profilo installato con quella del repo: se sono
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
- Utente separato `_gasprove`: nascosto, senza login, senza home, senza password.
- Cartella `/Users/Shared/gas-prove`: dell'utente di Gas, del gruppo, permessi 2750.
- Profilo `/Library/Application Support/Gas/gabbia.sb`: di root, 644.
- Regola `/etc/sudoers.d/gas-gabbia`: l'utente di Gas può lanciare come `_gasprove` solo
  `sandbox-exec` e `kill -9 -1`. Limite dichiarato (review #1071): per via del `*` finale, la regola
  fissa l'utente di destinazione ma non impedisce di passare a `sandbox-exec` un altro profilo. La
  barriera è il comando costruito dal codice di Gas (`modules/gabbia`), che rifiuta un programma
  che non sia un percorso assoluto. La regola la può usare solo un processo che gira come utente
  di Gas, e il modello non ne lancia: dentro la gabbia gira come `_gasprove`, che non ha regole
  sudo.

## Cosa prova la sonda (`python3 gas.py doctor`)

Prima di tutto: il profilo installato è di root, non scrivibile e uguale a quello del repo.
Poi, in una copia di prova vuota creata e poi tolta:
- dentro la gabbia un comando innocuo parte (con `sudo -k`, quindi senza usare una password
  appena digitata: la prova vale anche subito dopo l'installazione);
- si scrive e si legge nella copia;
- non si legge un file civetta nella cartella di Gas;
- non si legge un file civetta leggibile da tutti in `/Users/Shared`, nemmeno dal percorso del
  volume dati (`/System/Volumes/Data/...`) né con un collegamento fisico creato nella copia;
- non si scrive in `/Users/Shared` né in `/tmp`;
- `curl` parte (controllo positivo), ma non arriva una connessione a un ascoltatore locale aperto
  dalla sonda;
- un processo lasciato in vita nella gabbia muore con `kill -9 -1` (l'arresto funziona davvero).

I comandi partono senza input (stdin chiuso) e con un ambiente minimo: solo `PATH`, e la cartella
temporanea della copia come `HOME` e `TMPDIR`.

Basta una prova fallita perché la gabbia risulti assente.

## Per togliere tutto

Un comando per passo, con la password dell'amministratore:
```
sudo rm -f /etc/sudoers.d/gas-gabbia
```
```
sudo rm -f "/Library/Application Support/Gas/gabbia.sb"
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

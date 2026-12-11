# Guida: accendere il server di Gas (Netcup), passo passo

Roadmap R5 e capitolo 8 di `reports/roadmap.md`. Lo script `scripts/server/installa_server.sh`
fa quasi tutto da solo. Si può rilanciare quante volte vuoi: ogni passo salta ciò che è già fatto.
`IP` qui sotto è l'indirizzo del server che ti dà Netcup.

**Cosa fa lo script:**
- fuso orario `Europe/Rome`, così le 03:00 del giro notturno sono le 03:00 italiane;
- aggiornamenti automatici, con riavvio alle 04:30 quando servono;
- fail2ban;
- muro di rete: entra solo SSH;
- utente `amministratore` con sudo, entra solo con chiave;
- niente accesso SSH per root e niente password;
- utente `gas` senza privilegi;
- memoria di scambio da 4 GB;
- recinto bwrap;
- copia del repo, ambiente Python;
- servizi: bot Telegram sempre acceso (se cade riparte da solo ogni 30 secondi, senza mai arrendersi), giro notturno alle 03:00 col timer, ripresa dei compiti al boot;
- allarme su Telegram se un servizio cade, controllo «uomo morto» ogni 15 minuti; al massimo un messaggio all'ora per servizio.

Lo script non contiene nessuna chiave. Le chiavi le metti tu nel file `.env` sul server (passo 6).

## 0. Prima dell'acquisto e prima di toccare SSH

- Imposta un metodo di pagamento valido e un avviso di fatturazione. Lezione del 14 settembre: il server era andato perso per 26 euro non pagati.
- Attiva l'accesso a due fattori sull'account Netcup e scrivi il codice di recupero su carta.
- Scegli una macchina KVM x86 con circa 8 GB di RAM, con Debian 12 oppure Ubuntu 24.04.
- Apri la console di emergenza di Netcup (Server Control Panel) e prova che risponde. È l'unica via di rientro se l'accesso SSH si chiude.

## 1. Sul Mac: una chiave SSH nuova, solo per questo server

```
ssh-keygen -t ed25519 -f ~/.ssh/gas_server -C gas-server
```

## 2. Sul Mac: manda la chiave e gli script al server

Usa la password di root che ti dà Netcup. Prima aggiorna il repo sul Mac.

```
cd ~/Gas && git pull
```

```
scp ~/.ssh/gas_server.pub root@IP:/root/chiave.pub
```

```
scp -r ~/Gas/scripts/server root@IP:/root/
```

## 3. Sul server, da root: lancia lo script

```
ssh root@IP
```

```
CHIAVE_SSH=/root/chiave.pub bash /root/server/installa_server.sh
```

Al primo giro lo script si ferma al passo 9 con «REPO NON COPIATO» e stampa una chiave che comincia con `ssh-ed25519`. È normale: vai avanti col passo 4.

**Non chiudere questa finestra** finché il passo 4 non è riuscito.

## 4. Password per sudo, poi prova da una seconda finestra

Nella finestra di root:

```
passwd amministratore
```

Apri una **seconda** finestra del Terminale sul Mac:

```
ssh -i ~/.ssh/gas_server amministratore@IP
```

```
sudo true
```

Se entri e `sudo true` non dà errori, puoi chiudere la finestra di root: da ora root non entra più via SSH.

Se non entri, NON chiudere la finestra di root e scrivimi.

## 5. Su GitHub: la chiave di deploy (sola lettura)

1. Apri il repo Gas su GitHub, poi Settings, poi Deploy keys, poi Add deploy key.
2. Titolo: `server netcup`. Incolla la chiave stampata al passo 3.
3. Lascia **spento** «Allow write access».

Poi, nella finestra di `amministratore`, rilancia lo script:

```
sudo bash /root/server/installa_server.sh
```

Le chiavi di github.com lo script le prende dall'elenco ufficiale di GitHub in HTTPS: non devi confrontare impronte a mano.

## 6. Le chiavi di Gas (`.env`)

```
sudo -u gas nano /home/gas/Gas/.env
```

- Scrivi una riga `NOME=valore` per ogni chiave, senza commenti sulla stessa riga.
- Usa gli stessi nomi del `.env` del Mac: `GEMINI_API_KEY`, `GROQ_API_KEY`, `OPENROUTER_API_KEY`, `TELEGRAM_BOT_TOKEN`, `TELEGRAM_ALLOWED_IDS`, `ELEVENLABS_API_KEY`, il tetto di spesa e le altre che usi.
- Usa chiavi **nuove**, come chiede il capitolo 8.
- Il bot Telegram non deve mai girare con lo stesso token su due macchine. Usa un bot nuovo per il server, oppure spegni prima quello del Mac.

Salva con Ctrl+O, Invio, poi esci con Ctrl+X. Poi rilancia lo script: vedendo il token, accende i servizi.

```
sudo bash /root/server/installa_server.sh
```

## 7. Solo se sul Mac usi il catalogo del giro notturno

Sul Mac (il file va nella casa di `amministratore`, mai in `/tmp`, dove anche Gas può scrivere):

```
scp -i ~/.ssh/gas_server ~/.gas_notte.yaml amministratore@IP:gas_notte.yaml
```

Sul server:

```
sudo -u gas tee /home/gas/.gas_notte.yaml < ~/gas_notte.yaml > /dev/null && sudo -u gas chmod 600 /home/gas/.gas_notte.yaml && rm ~/gas_notte.yaml
```

## 8. Controlli finali

```
sudo -u gas bash -c 'cd /home/gas/Gas && .venv/bin/python gas.py doctor'
```

```
systemctl status gas-telegram
```

```
systemctl list-timers 'gas-*'
```

Prova dell'allarme. Deve arrivarti un messaggio su Telegram:

```
sudo -u gas /home/gas/Gas/scripts/server/allarme.sh caduto prova.service
```

Infine scrivi al bot su Telegram e controlla che risponda.

Prova del crollo, da fare il primo giorno (verifica esterna #451, V-1). Si «uccide» il bot di proposito:

```
sudo systemctl kill -s KILL gas-telegram
```

Entro un minuto dovrebbe arrivarti «finito con un errore», e dopo 30 secondi il bot riparte da solo. Controlla:

```
systemctl status gas-telegram
```

Se il messaggio non arriva, scrivimelo. L'allarme che arriva di sicuro è quello dell'«uomo morto», che può tardare fino a 15 minuti.

## Aggiornare Gas in futuro

Rilancia lo script. Scarica le novità del repo, aggiorna l'ambiente Python e i servizi, e riavvia il bot.

```
sudo bash /root/server/installa_server.sh
```

I file dei servizi li prende dalla copia in `/root/server`, non dal repo di Gas. È voluto: Gas può modificare la sua copia, ma non deve poter decidere cosa gira da root. Se cambiano gli script del server, ricopiali dal Mac prima di rilanciare. Siccome root non entra più via SSH, passa da `amministratore`, e mai da `/tmp`: lì anche Gas può scrivere. Lo script si rifiuta di partire se la sua copia non è di root o è scrivibile da altri.

Sul Mac:

```
scp -i ~/.ssh/gas_server -r ~/Gas/scripts/server amministratore@IP:server-nuovo
```

Sul server:

```
sudo rm -rf /root/server && sudo cp -r ~/server-nuovo /root/server && sudo chown -R root:root /root/server && sudo chmod -R go-w /root/server && rm -rf ~/server-nuovo
```

## Decisioni ancora tue (non le fa lo script)

Le prime due sono **da decidere all'acquisto** (M1, 10 dicembre).

1. **Backup fuori dal server.** Il capitolo 8 lo vuole dal primo giorno. Lo script per ora non lo fa. **Raccomandazione:** un backup cifrato ogni notte di memoria e cronologia di Gas, verso lo spazio di storage del fornitore oppure verso il Mac. La password del backup resta fuori dal server.
2. **Claude sul server.** Con `GAS_SOLO_OPUS` acceso (è il default), tutto quello che scrivi a Gas va solo a Claude Opus. Se sul server Claude non è disponibile, Gas si ferma e te lo dice. **Raccomandazione: sì, serve.** Senza Claude, il Gas del server non risponde. Le regole d'uso dell'abbonamento vanno riverificate prima di installarlo (CLAUDE.md §2, roadmap R2 e capitolo 11).
3. **Su Ubuntu 24.04** lo script allarga una regola di AppArmor (gli «user namespace» non privilegiati), perché il recinto bwrap di Gas ne ha bisogno. Su una macchina usata solo da Gas è accettabile. Su Debian 12 questa regola non esiste e non serve.

Limiti noti:
- se riparte solo il bot (crollo, aggiornamento) i compiti in sottofondo già lanciati continuano; se riparte il server (anche dopo gli aggiornamenti delle 04:30) si fermano e li riprende il servizio di avvio;
- gli script vanno tenuti in `/root/server`: lo script si rifiuta di partire da una cartella che altri possono modificare (per esempio `/tmp`);
- il giro notturno manda l'allarme anche quando un solo compito della notte fallisce; il resoconto del mattino dice quale;
- i registri dei servizi stanno nel giornale di sistema (`journalctl -u gas-telegram`), che si ripulisce da solo;
- `gas_debug.log` va controllato a mano;
- l'allarme ha bisogno di Telegram: se cade la rete del server, non può arrivare (un allarme esterno gratuito, tipo ntfy, è in R6);
- l'«uomo morto» può dare un falso allarme se capita proprio mentre il bot riparte (al massimo uno all'ora);
- i due allarmi dello stesso servizio («finito con un errore» e «non attivo») condividono il limite di uno all'ora: dopo il primo, il secondo entro l'ora non arriva.

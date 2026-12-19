# Bot Telegram di Gas come servizio (Mac)

Il bot (`python gas.py telegram`) gira come servizio launchd dell'utente: parte da solo
all'accesso e dopo ogni riavvio del Mac, senza tenere aperta una finestra di Terminal.app.

- **Accendere** (dalla cartella di Gas, con il bot a mano già chiuso):
  `bash scripts/telegram/installa.sh`
- **Riavviare dopo un `git pull`** che tocca `gas.py` o `modules/`:
  `launchctl kickstart -k gui/$(id -u)/com.gas.telegram`
- **Spegnere** (non riparte più nemmeno al prossimo accesso):
  `bash scripts/telegram/spegni.sh`
- **Log**: `~/Library/Logs/gas-telegram.log` (avvio e uscita); gli errori del bot restano in
  `gas_debug.log`.

Come funziona:

- La chiave del bot e la chat ammessa stanno solo nel `.env`: il plist non le contiene
  (`gas.py` legge il `.env` da sé).
- `caffeinate -s` tiene sveglio il Mac finché il bot gira (solo con l'alimentatore attaccato,
  come prima a mano).
- Se il bot cade con un errore, launchd lo riavvia, al massimo una volta ogni 30 secondi.
  Un'uscita pulita (Ctrl-C o lo spegnimento di launchd) non lo riavvia.
- Un solo bot per cartella: il lucchetto `.gas_telegram.lock` fa uscire un secondo bot con un
  messaggio chiaro (codice 3), perché due bot sulla stessa chiave si rubano i messaggi
  (HTTP 409). Se il servizio trova un bot acceso a mano, riprova ogni 30 secondi e prende il
  posto appena quello si chiude.

## Limiti da sapere

- Il servizio va fermato con `bash scripts/telegram/spegni.sh` o riavviato con `launchctl kickstart -k`: un `pkill` o un `kill` al bot lo fa uscire in ordine (codice 0) e launchd NON lo riaccende fino al prossimo accesso o al prossimo `kickstart`.
- Se accendi anche un bot a mano, quello del servizio esce ogni 30 s (codice 3, «già acceso») finché il bot a mano resta acceso. Nel log l'avviso compare la prima volta e poi al massimo una volta all'ora, col numero dei tentativi taciuti; quando il lucchetto si libera il servizio lo scrive. Lo stesso vale se Telegram non risponde all'avvio (getMe): il conto sta in `.gas_telegram.avvisi.json` accanto al lucchetto, e `installa.sh` lo azzera. Lanciato a mano in un terminale, il bot scrive sempre tutto.
- **Un messaggio interrotto a metà non si ripete**: se spegni o riavvii il bot (Ctrl-C, `spegni.sh`, `kickstart -k`) mentre Gas sta rispondendo, all'uscita il bot dice a Telegram che quel messaggio è già stato preso, così alla ripartenza non torna (niente risposta doppia, niente azione fatta due volte). La risposta però può mancare o essere a metà: in `gas_debug.log` trovi «update N interrotto a metà», e conviene riscrivere il messaggio. Se all'uscita Telegram non risponde (tetto circa 5-10 s), il messaggio può tornare come prima e il log lo dice.
- Il lucchetto «un solo bot» vale per UNA cartella di Gas: due copie di Gas in cartelle diverse con la stessa chiave del bot girerebbero insieme. Vale anche per il server (R5, `scripts/server/systemd/gas-telegram.service.in`): **prima di accendere il bot sul server spegni quello del Mac** con `bash scripts/telegram/spegni.sh`, altrimenti i due si contendono i messaggi (Telegram risponde 409) senza avvisarti (bot #503 V-1). Se il lucchetto non si può usare (file system senza `flock`, permessi), il bot parte lo stesso e lo scrive nel log.
- `installa.sh` cerca un bot acceso a mano con `pgrep -f 'gas\.py telegram'`: può fermarsi per un altro processo con quella scritta, e non vede un bot lanciato in un altro modo.
- Se nel `.env` manca `GAS_CLAUDE_BIN` e `claude` si trova, `installa.sh` lo aggiunge in fondo al `.env` (come l'installazione della voce): sotto launchd il PATH non trova `claude`.


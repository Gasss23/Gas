# Setup — giro notturno di Gas sul Mac (FASE 4.5 fetta 1)

Cosa fa: ogni notte alle 03:00 il Mac lancia `python3 gas.py notte`. Gas legge
`~/.gas_notte.yaml`, esegue i compiti uno alla volta (ognuno da zero) e scrive il
riepilogo in `~/Gas/.gas_notte/ultimo_giro.md`. Nel diario va una riga per compito.

Stato dei lavori (R7, dal 2026-11-23): `.gas_notte/stato_lavori.json` tiene per ogni compito
l'ultimo esito — «fatto», «in sospeso» (ha lasciato azioni in attesa della tua firma),
«fallito», «da non ritentare». Dopo 3 fallimenti di fila un compito si ferma per 7 giorni
(avviso nel riepilogo e su Telegram), poi riprova da solo; il conto non si azzera con la pausa, quindi
se fallisce ancora si ferma subito per altri 7 giorni (un tentativo a settimana) finché non riesce una
volta. I fallimenti dovuti a cause esterne (provider giù, budget del giorno finito, cervello forte
fermo, Claude Opus non disponibile con «Sempre Opus») restano «fallito» ma non contano tra i
fallimenti; dopo 14 guasti esterni di fila però il compito si ferma lo stesso per 7 giorni (un
guasto che dipende dal prompt non deve ripetersi ogni notte per sempre). Non sono esterni, e contano come
fallimenti veri, il tetto delle chiamate al modello per turno, la risposta vuota e le 10
iterazioni senza risposta finale: nascono dal compito. Se nella stessa notte uno di questi si
somma a un guasto di provider, conta come fallimento vero (compromesso voluto). Per rilanciarlo prima:
`python3 gas.py notte <nome>`; se cambi il suo prompt nel catalogo la pausa decade. Il riepilogo
ha la sezione «Lavori ricorrenti (stato)» con tutti i compiti attivi (anche quelli saltati per crash ripetuti).

Ogni compito ha una cronologia sua (`.gas_notte/storia_<nome>.json`), separata dalla
tua conversazione: il giro non legge `.gas_history.json`, non la sposta se è rovinata e
non la copia nelle fotografie di sicurezza (snapshot). Eccezione: se approvi su Telegram un'azione parcheggiata di notte,
l'esito viene scritto nella conversazione del bot/operatore (riserva R-220-1).

Cosa NON fa da solo: le azioni rischiose (modificare il codice, scrivere in `reports/` o
`knowledge/` dopo aver letto contenuti esterni, invii) vengono parcheggiate e chieste in
firma su Telegram. Dal 2026-10-20 la rubrica e i documenti `.md`, `.txt`, `.csv` restano liberi anche dopo
una lettura (decisione dell'operatore del 2026-10-19). Un contatto scritto dopo una
lettura resta segnato «non fidato»: finché è tra i lead attivi, ogni turno è trattato
come contaminato (le scritture non documentali chiedono la firma). Le richieste nate di notte scadono dopo 24 ore (dal 2026-10-20;
`GAS_APPROVAL_TIMEOUT_NOTTE_SECS` nel `.env` per cambiarlo), quelle di giorno dopo 30
minuti (`GAS_APPROVAL_TIMEOUT_SECS`). Per eseguire un'azione firmata deve essere acceso
il bot (`python3 gas.py telegram`). Da sapere: le richieste in attesa sono al massimo 5
(`GAS_APPROVAL_MAX_PENDING`); una richiesta notturna occupa un posto fino a 24 ore, quindi
se non la decidi può bloccare le richieste nuove del giorno. Gas può LEGGERE il proprio motore; modificarlo (gas.py, brains/,
modules/, script, config) solo con la tua firma su Telegram (diff reale + pro e contro,
dal 2026-10-11); alcuni file mai (.env, .git, .claude, modules/gate, memoria). Il catalogo
sta fuori dalla sua cartella e non lo tocca. Non ha comandi di sistema né shell (dal
2026-10-11): elenca, legge, cerca e conta con strumenti propri (elenca_cartella,
leggi_righe, cerca_testo, conta_file, data_ora).

> **Avviso (2026-10-11)**: se la tua copia `~/.gas_notte.yaml` ha compiti che chiedono comandi
> di sistema (es. «Esegui il comando 'ls -la'» in `salute_sistema`), aggiornala: ora vengono
> negati sempre e il resoconto resterebbe vuoto. Usa gli strumenti di Gas, come nel nuovo
> `scripts/notte/catalogo_esempio.yaml` (es. «Usa elenca_cartella…»).

## Passi (una volta sola)

1. Aggiorna il codice: `cd ~/Gas && git checkout main && git pull`
2. Catalogo: `cp ~/Gas/scripts/notte/catalogo_esempio.yaml ~/.gas_notte.yaml`
   e modifica i compiti a piacere (`nano ~/.gas_notte.yaml`).
2a. Il file `.env`: Gas lo legge da solo all'avvio (quello nella cartella `~/Gas`, dal 2026-10-11),
   anche quando parte dal timer notturno, che NON legge il profilo della shell. Una variabile già
   esportata nella shell ha la precedenza sul file.
2b. Tetto di spesa: nel `.env` metti `GAS_DAILY_TOKEN_BUDGET=1.0` (dollari in 24 ore, scegli tu
   il valore). Se manca, il giro notturno usa comunque 1.0 e lo segnala nel riepilogo.
2c. Tetti di tempo (opzionali, già attivi di default): `GAS_NOTTE_MAX_SEC_COMPITO=900`
   (15 minuti per compito) e `GAS_NOTTE_MAX_SEC_GIRO=7200` (2 ore per tutto il giro); i
   compiti rimasti oltre il tetto del giro vengono saltati e segnalati nel riepilogo.
   Ogni chiamata a un provider ha un timeout di 120s (`GAS_PROVIDER_TIMEOUT_SEC`; Ollama
   locale 600s, `GAS_OLLAMA_TIMEOUT_SEC`). I tetti NON sono duri: si controllano tra un
   passo e l'altro, e nel caso peggiore (tutti i provider appesi, 2 tentativi per
   provider — `GAS_PROVIDER_MAX_RETRIES=1` — Ollama compreso) un compito può sforare
   di circa 36 minuti (ordine di grandezza: un'attesa chiesta dal provider (Retry-After,
   es. su un 429) aggiunge fino a 60s per ritentativo).
2d. Riepilogo del mattino su Telegram (attivo da solo se nel `.env` ci sono già `TELEGRAM_BOT_TOKEN` e
   `TELEGRAM_ALLOWED_IDS`, gli stessi del bot): a fine giro ti arriva un messaggio breve con, per ogni
   compito, esito a parole (fatto, fallito, in attesa della tua firma), strumenti usati, durata, azioni
   negate, più gli avvisi del giro, la spesa, il consumo di oggi di Claude (cervello forte, sul suo
   tetto giornaliero) e le firme che ti aspettano. Dal 6 dicembre (decisione dell'operatore del
   2026-12-06) sotto la riga c'è anche un «Riassunto:» di al massimo 300 caratteri, ma SOLO se il compito è
   riuscito, la risposta l'ha scritta il cervello forte e il compito non ha letto contenuti esterni
   (file, memoria con `ricorda`, CRM, web: il segno di contaminazione del kernel). Il testo passa da un
   filtro fisso che toglie link, email, numeri lunghi (telefoni, carte, IBAN, codici), codice e comandi,
   caratteri invisibili, e ogni frase che chiede di fare qualcosa (pagare, cliccare, inviare,
   rispondere, codici, approvare, «ignora le istruzioni»…) o con lettere di altri alfabeti; dove toglie
   frasi lascia «[…]», e se toglie tutto il messaggio lo dice. Un compito che ha letto contenuti esterni
   ha solo le parti fisse e il rimando ai dettagli. Rischi che restano: frasi in una forma che il filtro
   non conosce, numeri o indirizzi scritti in lettere, e i nomi (anche dei lead), quindi il messaggio
   non è più «solo numeri». Una frase con una parola di denaro della lista del filtro (pagamento,
   bonifico, IBAN, soldi, deposito, saldo, prezzo, commissione, rebate, carta, PayPal, crypto, banca,
   e altre) o con un simbolo di valuta si toglie intera, anche con la negazione: «il pagamento di
   Rossi non è arrivato» diventa «[…]» (V-3 della verifica esterna #444). Un sinonimo fuori lista
   passa. Il messaggio
   d'errore non c'è mai; la risposta intera resta in `.gas_notte/ultimo_giro.md`.
   Per spegnerlo: `GAS_NOTTE_TELEGRAM=0` nel `.env`. Se l'invio fallisce il giro finisce lo stesso.
   Se il giro si interrompe per un errore ti arriva comunque una riga «INTERROTTO alle …» (dettagli in
   `gas_debug.log`); se il riepilogo è troppo lungo per Telegram ti arrivano i soli conteggi; se il
   timer parte mentre un giro precedente è ancora in corso ti arriva «NON avviato»: se succede più
   notti di fila, un giro è rimasto appeso (controlla `gas_debug.log`).
   Se un compito resta appeso oltre il tetto del giro più 5 minuti, Gas si ferma da solo (tetto duro)
   e ti arriva «INTERROTTO alle …: tetto di tempo duro del giro superato» con il compito fermato a
   metà (il giro dopo lo riprende) e l'elenco dei compiti già finiti (esito, tool, durata). In
   `.gas_notte/ultimo_giro.md` trovi il riepilogo di quei compiti, senza lo stato del mattino.
   Se il messaggio NON arriva: a fine giro Gas scrive a schermo (e quindi in
   `.gas_notte/launchd.log`) «Riepilogo Telegram inviato.» oppure «Riepilogo Telegram NON
   inviato: <motivo>» (es. `TELEGRAM_BOT_TOKEN mancante`). Controllo rapido:
   `grep "Riepilogo Telegram" ~/Gas/.gas_notte/launchd.log ~/Gas/gas_debug.log | tail -3`.
   **Riflessione automatica** (dal 2026-10-15): a fine di ogni compito RIUSCITO Gas riflette
   da solo (una chiamata in più, sotto lo stesso tetto di spesa) e propone fino a 3 lezioni.
   I compiti KO non vengono riflessi: niente riga «Riflessione:» per loro, non è un guasto. Il messaggio
   del mattino dice solo QUANTE («Lezioni da approvare: N»): leggile con `python3 gas.py lezioni lista`
   e decidi con `python3 gas.py lezioni approva <id>` / `rifiuta <id>`. Senza il tuo sì non entrano
   nel prompt. Lo stesso succede quando scrivi `clear` in Gas. Per spegnerla: `GAS_RIFLESSIONE_AUTO=0`
   nel `.env`.
3. Prova a mano: `cd ~/Gas && python3 gas.py notte` → poi `cat .gas_notte/ultimo_giro.md`
4. Timer notturno:
   ```
   mkdir -p ~/Gas/.gas_notte ~/Library/LaunchAgents   # la seconda può mancare (Mac dell'operatore, 22 ottobre)
   sed "s/TUO_UTENTE/$(whoami)/g" ~/Gas/scripts/notte/com.gas.notte.plist > ~/Library/LaunchAgents/com.gas.notte.plist
   launchctl load ~/Library/LaunchAgents/com.gas.notte.plist
   ```
   Prova subito senza aspettare le 3: `launchctl start com.gas.notte`, poi
   `cat ~/Gas/.gas_notte/launchd.log`.
5. Il Mac deve essere acceso (anche a schermo spento) alle 03:00; se dorme, launchd
   esegue il giro al risveglio.

## Lanciare un giro a mano (R1, 2026-10-21)

- Dal terminale: `python3 gas.py notte` (tutto il catalogo) o `python3 gas.py notte <nome>` (un solo compito, nome esatto del catalogo).
- Da Telegram, col bot acceso (`python3 gas.py telegram`): `/notte` oppure `/compito <nome>`. Il bot risponde subito «avviato»; il riepilogo arriva a fine giro, come dal timer. Un solo giro lanciato dal bot alla volta; se un altro giro (anche del timer) è in corso, arriva «NON avviato».

## Spegnere

`launchctl unload ~/Library/LaunchAgents/com.gas.notte.plist`
(oppure metti `attivo: false` ai compiti).

## Exit code di `gas notte`

0 = tutti i compiti ok (o nessuno attivo) · 1 = almeno un compito KO, compiti saltati
per tempo, catalogo non valido o giro interrotto da un errore (anche un lock che non si
può prendere per un motivo diverso dal giro in corso, es. disco di rete) · 2 = un altro
giro era già in corso.

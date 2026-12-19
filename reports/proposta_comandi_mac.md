# Gas che esegue comandi sul Mac e prova da solo le sue modifiche — proposta (2026-12-19)

> Richiesta dell'operatore del 19-12 (via M1): Gas deve eseguire comandi sul Mac in autonomia e provare
> da solo le proprie modifiche, con una «chiave di sicurezza» contro errori e cicli infiniti.
> All'operatore restano solo le decisioni importanti.
> Questa è la **fetta 1: solo proposta scritta, nessun codice**. Le scelte in fondo (§8) le fa l'operatore.
> Sotto-chat di M1, ramo `claude/mac-comandi-gabbia`.

## 1. Com'è oggi (verificato nel codice il 19-12)

- `run_command` esiste ma **non viene offerto al modello**: la lista dei comandi permessi è vuota dal
  11-10 (`SHELL_ALLOWLIST` in `gas.py`, FETTA 1 PR B). Al suo posto Gas ha strumenti suoi in Python
  per leggere, cercare, contare ed elencare (roadmap R0: una lista di comandi di sistema non si chiude mai).
- Il recinto che c'è è scritto per Linux: **bwrap** (rete chiusa, disco in sola lettura, home
  nascoste). Sul Mac bwrap non esiste. Per questo il doctor del Mac dice che `run_command` non è offerto.
- Quello che resta valido anche sul Mac: niente shell (niente pipe, redirezioni, `$(…)`), argomenti
  solo dentro la cartella di Gas, ambiente del processo ripulito dalle variabili con KEY, TOKEN,
  SECRET, PASSWORD, tetto di 60 secondi, modalità di prova a secco (`GAS_SHELL_MODE=dry_run`).
- **Per il Mac c'è già lo strumento `manutenzione`** (`modules/manutenzione/__init__.py`, da
  `reports/proposta_terminale_A.md`, scelta dell'operatore del 9/11): poche azioni con nome, senza
  argomenti liberi.
  - `stato_gas` (doctor) e `log_voce` sono libere, in sola lettura.
  - `aggiorna_gas` (pull e installazione) e `riavvia_voce` (server voce e ascolto) vanno sempre alla
    firma coi bottoni, mai a voce, mai di notte (23-7).
  Questa proposta **non la cambia**: i comandi nella gabbia servono a provare il codice in una copia,
  non a gestire il Mac.
- **La strada B** di `reports/proposta_terminale_autonomia.md` (9/11, rimandata): Gas avvia
  `claude -p` con la sua shell in una copia del repo, per i lavori di sviluppo. È un'alternativa per
  la parte «programmarsi»; vedi il §2.
- Garanzie che oggi dipendono dal fatto che `run_command` è spento, e che vanno **rifatte** se si
  riapre con un interprete come Python (`reports/mani_voce_piano.md` §7, passo 1bis):
  - il modello non può leggere la chiave privata della firma (`~/.config/gas/comandi_ed25519`);
  - non può leggere il `.env`, né la memoria (`.gas_memory.db`), né la cronologia.
  Lo fissa il test `test_chiave_privata_fuori_dalla_portata_del_modello`.

**Il punto chiave.** Per «provare le proprie modifiche» Gas deve far girare i test, cioè Python. Con
Python dentro, una lista di comandi non protegge più niente: Python può fare tutto. **La barriera vera
diventa la gabbia del sistema operativo**, non la lista.

## 2. La gabbia: le opzioni

| Opzione | Come funziona | Pro | Contro |
|---|---|---|---|
| **A. Seatbelt** (`sandbox-exec`, già nel Mac) | Ogni comando parte dentro un profilo che dice cosa può leggere, scrivere e se può usare la rete. | Niente da installare. Leggerissimo (millisecondi). Blocca rete e file per percorso. Lo usano strumenti diffusi (Chromium, gli agenti a riga di comando di OpenAI e Anthropic). | Apple lo segna come deprecato da anni: un macOS futuro potrebbe toglierlo. Il profilo va scritto e provato sul Mac vero. Non limita CPU, memoria e numero di processi: quei tetti vanno fatti a parte (§3). |
| **B. Utente macOS separato** (es. `gasprove`) | I comandi girano come un altro utente, che per i permessi dei file non vede la home dell'operatore. | Isolamento dei file robusto e semplice da capire. Il tetto di processi «per utente» diventa sensato. | Serve un'impostazione da amministratore (utente nuovo e regola `sudo` stretta). Da solo non blocca la rete: va unito ad A. |
| **C. Macchina virtuale Linux leggera** (Lima/Colima, OrbStack, oppure `container` di Apple sui Mac con chip Apple e macOS recente) | I comandi girano in un Linux dentro il Mac. | Riusa il recinto bwrap già scritto e provato. Isolamento più forte. Tetti di CPU e memoria della macchina. | Da installare (un'installazione = firma). 1-2 GB di memoria e qualche GB di disco. Più lenta ad avviarsi. I test girano su Linux, non su macOS: quello che dipende dal Mac (launchd, audio) non si prova. |
| **D. Docker Desktop** | Come C, con i container. | Strumento noto. | Il più pesante; licenza a pagamento per le aziende grandi. |
| **E. Sul server Netcup** (R5) | I comandi girano sul server, dove bwrap c'è. | Recinto già pronto. Il Mac resta pulito. | Il server non è ancora acceso. Sul Mac non cambia niente. |
| **F. Strada B: `claude -p` con la sua shell in una copia** (proposta del 9/11) | Gas dà il lavoro di sviluppo a Claude Code, che lavora in una copia su un ramo nuovo. | Molto più bravo a programmare del giro di Gas. | Claude Code ha una shell vera e ha bisogno di rete verso Anthropic: la gabbia senza rete non basta. Servirebbe un filtro della rete, per esempio il proxy filtrante che Gas ha già per il web (`modules/web/proxy.py`). Le regole d'uso dell'abbonamento vanno riverificate sulla pagina ufficiale (CLAUDE.md §2). |

**Raccomandazione: A (Seatbelt) insieme a B (utente separato), con i tetti del §3 e la copia di
lavoro del §5.** A è l'unica che non chiede installazioni, ed è lo stesso tipo di gabbia che usano
gli agenti a riga di comando sul Mac. B serve davvero, non solo come rinforzo: senza un utente
separato un processo può uscire dal gruppo e sfuggire ai tetti e allo STOP (§3). Quindi l'utente
separato va creato **prima** della fetta che offre i comandi al modello.
C solo se un giorno Apple toglie Seatbelt o serve più isolamento. F dopo, con una proposta sua, come
già raccomandato il 9/11: prima si prova la gabbia sui test.

### Profilo della gabbia (A)

- **Si parte da «tutto vietato»** e si apre solo il necessario:
  - **lettura**: la copia di lavoro, il Python del venv di prova (in sola lettura, vedi sotto) e le
    librerie di sistema che servono a Python e a git;
  - **scrittura**: SOLO la copia di lavoro e una cartella temporanea sua.
- **Dove stanno i file, con l'utente separato.** L'utente separato non deve dipendere dalla home
  dell'operatore. Per questo:
  - la copia di lavoro sta fuori dalla home, per esempio in `/Users/Shared/gas-prove/<id>`, e
    l'utente separato ci deve poter scrivere;
  - il Python usato nei test è un venv di prova nella stessa cartella condivisa, con le stesse
    versioni del venv di Gas e in sola lettura per l'utente separato; il venv dell'operatore
    `~/Gas/.venv` non si tocca. Il venv di prova lo prepara l'operatore (o Gas con la firma) fuori
    dalla gabbia, perché serve la rete, e va rifatto quando cambiano i requisiti;
  - la home dell'operatore resta chiusa per lui: lo garantiscono sia i permessi sia il profilo
    Seatbelt.
- **La regola `sudo` stretta** permette all'utente di Gas di lanciare come utente separato solo
  poche cose fisse:
  - `sandbox-exec` col profilo fisso;
  - il comando che uccide tutti i processi di quell'utente (per i tetti e per lo STOP);
  - il passaggio della copia all'utente separato. Cambiare il proprietario di una cartella chiede
    l'amministratore, e l'utente separato non può copiare da solo `~/Gas`, che gli è vietata. Le
    strade possibili sono tre, e la scelta si fa e si prova nella fetta 2:
    - un terzo permesso fisso;
    - un gruppo condiviso con permessi dichiarati;
    - un pacchetto del repo (`git bundle`) lasciato nella cartella condivisa e clonato dall'utente
      separato dentro la gabbia.
  Tutto il resto è vietato. I passi esatti si scrivono e si provano nella fetta 2.
- **Sempre vietati, anche in lettura**:
  - la cartella vera `~/Gas`, venv compreso; lì stanno `.env`, `.gas_memory.db`, `.gas_history.json`
    e i file di stato del cancello;
  - `~/.config/gas`, con la chiave della firma e il token dell'agente;
  - `~/.ssh` e il Portachiavi (`~/Library/Keychains`);
  - il resto della home dell'operatore.
- **Rete**: nessuna, nemmeno verso Internet. Su 127.0.0.1 vedi la decisione 3: servirebbe a molti test
  del server voce, ma lì ascoltano anche il server voce vero e il CRM. Oggi sono protetti da token che
  la gabbia non può leggere, ma è comunque una porta in più.
- **Sonda all'avvio**, come quella di bwrap:
  - Gas prova a leggere un file civetta fuori dalla copia e ad aprire una connessione;
  - se la gabbia non li blocca, `run_command` NON viene offerto (fail-closed, come `os_strict` oggi);
  - il doctor lo dice in chiaro.
  Così un macOS nuovo che rompe Seatbelt spegne i comandi invece di lasciarli scoperti.

## 3. I tetti

Seatbelt non limita le risorse. I tetti li mette il codice di Gas.

- **Senza utente separato** Gas lancia ogni comando in un gruppo di processi suo e lo uccide tutto
  insieme quando sfora. Ma un processo nella gabbia (per esempio Python) può uscire dal gruppo con
  `setsid` e sfuggire così a misura, uccisione e STOP, restando vivo dopo la fine del comando, sempre
  dentro Seatbelt ma senza tetti. Si può ridurre, cercando dopo ogni comando e allo STOP i processi
  rimasti con la cartella di lavoro nella copia, ma non chiudere.
- **Con l'utente separato** (opzione B) il problema si chiude: tutti i processi di quell'utente si
  contano e si uccidono insieme, ovunque siano finiti, e il limite di processi del sistema
  (`RLIMIT_NPROC`) vale per quell'utente.

| Tetto | Proposta | Come |
|---|---|---|
| Tempo per comando | 60 s di base, 15 minuti per i test (la suite del kernel ne chiede alcuni) | orologio del kernel, poi uccisione di tutti i processi dell'utente separato |
| CPU per comando | uguale al tempo | limite del sistema (`RLIMIT_CPU`) |
| Memoria per comando | 2 GB in tutti i processi dell'utente separato | misura ogni mezzo secondo e uccisione: su macOS i limiti di memoria del sistema non sono affidabili |
| Processi per comando | 64 | limite del sistema per l'utente separato (`RLIMIT_NPROC`), più la misura |
| File scritti | 100 MB a file, 2 GB per la copia | limite del sistema (`RLIMIT_FSIZE`) e controllo della cartella |
| Uscita al modello | 20 000 caratteri; il resto in un file tenuto dal kernel fuori dalla copia | taglio nel kernel |
| Comandi per turno | 5 (dentro il tetto di 10 giri di `run_turn`) | contatore del turno |
| Comandi per compito | 30, dentro l'ora massima del compito in sottofondo | contatore del compito |
| Al giorno | 200 comandi o 2 ore di CPU in tutto | conto in un file protetto dal cancello (livello 3), come il tetto della voce |

**Contro i cicli infiniti:** lo stesso comando con lo stesso esito 3 volte di fila ferma il compito.
Gas manda «mi sono fermato: il comando X dà sempre l'errore Y». Restano i salvavita che ci sono già:
il tetto del forte (25% del limite settimanale al giorno), le 10 chiamate per turno e l'ora per compito.

Rischi residui dichiarati:
- una «fork bomb» (un processo che si copia all'infinito) **non la ferma il tetto di CPU**, che vale
  per un processo alla volta: tanti processi piccoli ne consumano poca ciascuno. La ferma il limite di
  processi dell'utente separato; senza utente separato resta solo la misura, che può arrivare tardi;
- senza utente separato, la fuga dal gruppo descritta sopra.
Per questo l'utente separato è un requisito della fetta 3, non un'aggiunta facoltativa.

## 4. La chiave di arresto

1. **File STOP**: se esiste `~/Gas/STOP`, nessun comando parte e vengono uccisi entro un secondo
   tutti i processi dell'utente separato, anche quelli usciti dal gruppo. Gas lo fa con la seconda
   cosa permessa dalla regola `sudo` del §2: senza quella regola un processo di un altro utente non
   si può uccidere. L'operatore lo crea con un comando:
   ```
   touch ~/Gas/STOP
   ```
   oppure da Telegram (punto 2). Gas non può cancellarlo: il file sta al livello 3 del cancello. Lo
   toglie solo l'operatore.
2. **Da Telegram**:
   - `/ferma` (c'è già per il compito in sottofondo) uccide anche il comando in corso;
   - un comando nuovo, per esempio `/blocca`, crea il file STOP;
   - `/sblocca` lo toglie, solo dall'operatore e solo da un messaggio nuovo.
3. **A voce**: «Jarvis, fermati» vale come `/ferma`, anche detto da qualcuno nella stanza. Fermare va
   sempre nella direzione sicura. Lo sblocco invece mai a voce.
4. **Tetti automatici** del §3: arresto senza nessuno che guarda.

## 5. Come Gas prova le sue modifiche

1. **Copia pulita**: il kernel (non il modello) fa una copia locale del repo nella cartella
   condivisa del §2, poi la passa all'utente separato:
   ```
   git clone --no-local ~/Gas /Users/Shared/gas-prove/<id>
   ```
   `--no-local` copia gli oggetti invece di collegarli: un clone normale da un percorso locale crea
   collegamenti fisici (hardlink) ai file di `~/Gas/.git`, e cambiando il proprietario della copia
   l'utente separato potrebbe riscrivere il repo vero (regola 5 qui sotto).
   - niente rete, niente `.env` (non è nel repo), nessuna scrittura nella cartella vera;
   - una cartella per compito; si cancella dopo 7 giorni o dopo la firma. La cancella l'utente
     separato dentro la gabbia (è roba sua), non il kernel come operatore.
2. **Modifiche solo nella copia**: `write_file` e i comandi possono scrivere solo lì.
3. **Prova nella gabbia**: Gas lancia i test con il Python del venv di prova, legge l'esito, corregge e
   riprova, sempre dentro i tetti.
4. **Esito all'operatore** (Telegram, e a voce una frase corta):
   - cosa ha cambiato, in parole semplici;
   - quali test passano o falliscono;
   - il diff vero, allegato al messaggio.

   Il diff lo produce `git diff` dentro la gabbia, e il kernel lo riceve come uscita di quel comando,
   senza aprire file della copia (regole qui sotto). Così il kernel non lancia git su un repo di un
   altro utente: git recente lo rifiuta senza un'impostazione apposta. Dopo la copia il collegamento al repo d'origine (`~/Gas`) si toglie.
5. **Firma**: solo col sì dell'operatore il diff diventa una PR, e passa dalla catena di sempre
   (revisore, CI, bot, verifica esterna). Il codice vero del Mac cambia solo col merge e il
   `git pull`, come oggi. Come arriva alla PR lo decide l'operatore (decisione 6).

### Regole di sicurezza tra Gas e la copia (requisiti delle fette 3, 4 e 5)

La copia è in mano al codice che gira nella gabbia, cioè, in pratica, al modello. Il kernel invece
gira come operatore, fuori dalla gabbia, e vede tutto. Il pericolo è un collegamento simbolico creato
dentro la copia: per crearlo non serve poter leggere il file a cui punta. Se il kernel lo seguisse:
- un «diff» che punta a `~/Gas/.env`, alla chiave della firma o al token dell'agente verrebbe letto
  dal kernel e mandato all'operatore o al modello;
- un file di uscita che punta a `~/Gas/gas.py` verrebbe sovrascritto dal kernel.
Quindi:
1. **Il kernel non apre mai come operatore un percorso dentro la copia.** Tutto quello che va letto
   dalla copia (diff, esiti) lo legge l'utente separato dentro la gabbia, e il kernel riceve solo il
   testo sull'uscita del comando, col suo tetto. Se in qualche caso il kernel dovesse aprire un file
   della copia, solo senza seguire i collegamenti (`O_NOFOLLOW`) e dopo aver controllato tipo e
   proprietario del file.
2. **Il kernel non scrive mai nella copia dopo il passaggio all'utente separato.** Il clone (o il
   pacchetto `git bundle`) lo prepara prima, in una cartella creata come al punto 3. L'uscita oltre il
   tetto la salva in una cartella sua,
   fuori dalla copia e fuori da `/Users/Shared`.
3. **Cartelle e file non prevedibili.** L'id della copia (e dell'eventuale pacchetto) è casuale e si
   crea in un colpo solo, senza sovrascrivere niente che esista già, così nessuno può prepararlo prima.
4. **Diff ed esiti dei test sono dichiarazioni, non fatti.** Li produce codice che il modello
   controlla. Per questo:
   - alla firma il kernel salva l'impronta (sha256) dei byte esatti del diff mostrato all'operatore;
   - quando nasce la PR o la richiesta, si usa solo un diff con quella stessa impronta;
   - «quali test passano» è un'indicazione: conta solo la CI della PR, come per ogni PR.
5. **La copia non condivide mai file con `~/Gas`.** Niente collegamenti fisici (hardlink): il clone
   si fa con `--no-local`, oppure col pacchetto `git bundle`. Nella fetta 2 si prova sul Mac che
   nessun file della copia ha più di un collegamento.
6. **La cartella madre** (`/Users/Shared/gas-prove`) è dell'operatore e l'utente separato non ci
   può scrivere. Il kernel crea e clona lì la copia, poi la passa all'utente separato. Così tra la
   creazione e il clone nessuno può sostituirla con un collegamento.

## 6. Cosa resta sempre a firma (bottoni Telegram, mai a voce)

- Tutto ciò che esce dalla copia: scrivere nella cartella vera `~/Gas`, toccare servizi (`launchctl`)
  o file di sistema, cancellare fuori dalla copia.
- La rete: `git push` e `git fetch`, download, chiamate a siti.
- Installazioni: `pip install`, `brew`, dipendenze nuove.
- Segreti: `.env`, `~/.config/gas`, Portachiavi. Il modello non li legge mai, nemmeno con la firma
  (come oggi).
- La macchina di sicurezza: cancello, firma, profilo della gabbia, tetti, chiave di arresto. Questi
  cambiano solo con una PR passata dal revisore, dalla verifica esterna e dal secondo passaggio nella
  chat claude.ai; mai applicati da Gas.
- Merge: resta la regola di CLAUDE.md §10.

Libero, senza firma (principio dell'autonomia del 19-10: interno e reversibile): tutto quello che
succede dentro la copia di prova, dentro i tetti.

**La notte.** Oggi valgono due regole: «di notte solo proposte» (R10 della roadmap) e «mai di notte»
per le azioni di `manutenzione` che cambiano Gas (scelta del 9/11). Il lavoro nella copia non le
contraddice: non tocca Gas vero né `main` e produce solo una proposta (il diff), che si firma di
giorno. Fuori dalla copia di notte resta tutto vietato, come oggi.

## 7. Come costruirla (dopo le decisioni)

| # | Fetta | Rischio |
|---|---|---|
| 1 | Questa proposta | — |
| 2 | Profilo Seatbelt e sonda all'avvio, doctor che dice OK o KO. Nessun comando offerto al modello. Prova sul Mac con l'operatore, che crea anche l'utente separato (passi scritti nella fetta: servono i permessi da amministratore). | basso |
| 3 | Copia di prova, `run_command` nella gabbia e come utente separato, con una lista minima: Python del venv di prova con pytest; `git status`, `diff` e `log` nella copia. Più tetti e chiave di arresto. Requisiti: niente processi fuori controllo (fuga dal gruppo e fork bomb chiuse dall'utente separato, §3) e le regole tra Gas e la copia (§5, punti 1-3, 5 e 6). | **alto**: fetta di sicurezza, con revisore, verifica esterna e secondo passaggio |
| 4 | `write_file` confinato alla copia, diff ed esito all'operatore, firma con l'impronta del diff (§5, punto 4) | **alto**: tocca il confine fra gabbia e kernel |
| 5 | Dal diff firmato alla PR (secondo la decisione 6), solo con l'impronta firmata | medio |
| 6 | Se servono: azioni nuove dentro `manutenzione`, alle sue regole del 9/11 (per esempio servizi di Gas accesi, spazio disco), invece di comandi di sistema liberi | basso |
| 7 | Strada B (`claude -p` nella copia, con la rete filtrata), con una proposta sua, dopo qualche settimana di gabbia senza problemi | medio |

## 8. Decisioni che spettano all'operatore

1. **Gabbia**: Seatbelt più un utente macOS separato (raccomandato: l'utente separato serve a
   chiudere la fuga dei processi dai tetti, §3), oppure macchina virtuale Linux.
2. **Dove lavora Gas**: solo in una copia (raccomandato), oppure anche nella cartella vera `~/Gas`.
3. **Rete nella gabbia**:
   - nessuna (raccomandato per partire);
   - solo locale 127.0.0.1, che fa girare più test ma apre una porta verso server voce e CRM.
4. **Numeri dei tetti**: vanno bene quelli del §3, o altri?
5. **Chiave di arresto**: nomi `/blocca` e `/sblocca`; «fermati» a voce valido anche dalla stanza
   (raccomandato).
6. **Dal diff alla PR**:
   - la patch va nella richiesta di sviluppo (issue del repo privato) e la PR la apre l'esecutore o M1
     (raccomandato: nessun permesso nuovo a Gas);
   - oppure Gas spinge un ramo suo con un token dedicato, che oggi non esiste.
7. **Comandi fuori dalla copia**: oggi c'è `manutenzione`, con la scelta del 9/11 (stato e log
   liberi; aggiornamento e riavvio della voce a firma, mai a voce, mai di notte). Raccomandazione:
   confermarla così com'è; le azioni nuove (servizi accesi, spazio disco) si aggiungono lì, alle
   stesse regole. Se l'operatore vuole i riavvii liberi, è una modifica di quella scelta.
8. **Quando**: anche di notte e nei compiti in sottofondo, ma solo nella copia e dentro i tetti
   (raccomandato: è preparare proposte, coerente con «di notte solo proposte», vedi la fine del §6),
   oppure solo con l'operatore sveglio. Fuori dalla copia di notte resta tutto vietato.
9. **Strada B** (`claude -p` nella copia): dopo la gabbia, con una proposta sua (raccomandato, come
   il 9/11), oppure subito.

**Da verificare sul Mac prima della fetta 2** (l'operatore lancia e incolla l'output):
```
sw_vers
```
```
uname -m
```
```
which sandbox-exec
```

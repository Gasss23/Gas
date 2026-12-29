# Gas che esegue comandi sul Mac e prova da solo le sue modifiche — proposta (2026-12-19)

> Richiesta dell'operatore del 19-12 (via M1): Gas deve eseguire comandi sul Mac in autonomia e provare
> da solo le proprie modifiche, con una «chiave di sicurezza» contro errori e cicli infiniti.
> All'operatore restano solo le decisioni importanti.
> Questa è la **fetta 1: solo proposta scritta, nessun codice**.
> **Le scelte del §8 sono DECISE dall'operatore il 20-12 e prevalgono sul testo dei §2-§7**, scritto prima
> delle decisioni: dove dicono cose diverse (rete, tetti, PR, strada B), vale il §8.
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
    strade possibili erano tre (un terzo permesso fisso, un gruppo condiviso, un pacchetto
    `git bundle`). **Scelta nella fetta 2a: il gruppo condiviso** (`gasgabbia`, con l'utente di Gas
    e l'utente separato), senza un terzo permesso `sudo`: il kernel crea la copia chiusa (0700),
    la prepara e solo alla fine la apre al gruppo (`modules/gabbia`, `passa_al_gruppo`).
  Tutto il resto è vietato. I passi esatti sono in `scripts/gabbia/LEGGIMI.md` e
  `scripts/gabbia/installa.sh`. Dalla fetta 2b la regola non nomina più `sandbox-exec`: permette
  solo un lanciatore di root (`scripts/gabbia/lancia.sh`), che scrive da sé profilo, parametri e
  ambiente. Chi lo chiama sceglie solo l'id della copia e il comando (S-2 del secondo passaggio di
  M1). Il modello, dentro la gabbia, gira come utente separato e non ha regole sudo.
- **Sempre vietati, anche in lettura**:
  - la cartella vera `~/Gas`, venv compreso; lì stanno `.env`, `.gas_memory.db`, `.gas_history.json`
    e i file di stato del cancello;
  - `~/.config/gas`, con la chiave della firma e il token dell'agente;
  - `~/.ssh` e il Portachiavi (`~/Library/Keychains`);
  - il resto della home dell'operatore.
- **Rete** (SUPERATO dalla decisione 3 del §8: rete filtrata): nessuna, nemmeno verso Internet. Su 127.0.0.1 vedi la decisione 3: servirebbe a molti test
  del server voce, ma lì ascoltano anche il server voce vero e il CRM. Oggi sono protetti da token che
  la gabbia non può leggere, ma è comunque una porta in più.
- **Sonda all'avvio**, come quella di bwrap:
  - Gas prova a leggere un file civetta fuori dalla copia e ad aprire una connessione;
  - se la gabbia non li blocca, `run_command` NON viene offerto (fail-closed, come `os_strict` oggi);
  - il doctor lo dice in chiaro.
  Così un macOS nuovo che rompe Seatbelt spegne i comandi invece di lasciarli scoperti.

## 3. I tetti

> SUPERATO in gran parte dalla decisione 4 del §8: niente tetti per comando, turno o compito; restano il
> tetto dei token al giorno e l'arresto dopo un'ora senza output. Il ragionamento sull'utente separato vale ancora.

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
Per questo l'utente separato è un requisito della gabbia (fetta 2 del §7), non un'aggiunta facoltativa.

## 4. La chiave di arresto

1. **File STOP**: se esiste `~/Gas/.gas_gabbia/STOP`, nessun lavoro parte e quello in corso si ferma
   entro un secondo, con tutti i processi dell'utente separato, anche quelli usciti dal gruppo. Gas lo
   fa con la seconda cosa permessa dalla regola `sudo` del §2: senza quella regola un processo di un
   altro utente non si può uccidere. L'operatore lo crea da Telegram (punto 2) o dal terminale:
   ```
   python3 gas.py blocca
   ```
   Il modello non può toccarlo: la cartella `.gas_gabbia` gli è negata, in lettura e in scrittura. Lo
   toglie solo `/sblocca` dell'operatore (o l'operatore a mano).
2. **Da Telegram**:
   - `/ferma` (c'è già per il compito in sottofondo) ferma anche il lavoro nella gabbia, e ne salva le
     modifiche;
   - `/blocca` crea il file STOP e uccide subito tutto; le modifiche a metà si perdono, perché dopo lo
     STOP nella gabbia parte solo la pulizia della copia, con programmi di sistema;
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
   - niente rete per il clone (la rete filtrata della decisione 3 vale dentro la gabbia, dopo), niente
     `.env` (non è nel repo), nessuna scrittura nella cartella vera;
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
5. **Firma** (SUPERATO dalla decisione 6 del §8: la PR la apre Gas col suo token, il controllo dell'operatore è il merge): solo col sì dell'operatore il diff diventa una PR, e passa dalla catena di sempre
   (revisore, CI, bot, verifica esterna). Il codice vero del Mac cambia solo col merge e il
   `git pull`, come oggi. Come arriva alla PR lo decide l'operatore (decisione 6).

### Regole di sicurezza tra Gas e la copia (requisiti delle fette 2-5 del §7)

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
   - il kernel salva l'impronta (sha256) dei byte esatti del diff mostrato all'operatore (con la
     decisione 6 non c'è più una firma prima della PR: l'impronta si salva quando Gas manda l'esito);
   - quando nasce la PR, si usa solo un diff con quella stessa impronta, così la PR è esattamente
     quello che l'operatore ha visto;
   - «quali test passano» è un'indicazione: conta solo la CI della PR, come per ogni PR.
5. **La copia non condivide mai file con `~/Gas`.** Niente collegamenti fisici (hardlink): il clone
   si fa con `--no-local`, oppure col pacchetto `git bundle`. Dalla fetta 2a lo controlla il codice:
   `passa_al_gruppo` (`modules/gabbia`) rifiuta la copia se un file ha più di un collegamento.
6. **La cartella madre** (`/Users/Shared/gas-prove`) è dell'operatore e l'utente separato non ci
   può scrivere. Il kernel crea e clona lì la copia, poi la passa all'utente separato. Così tra la
   creazione e il clone nessuno può sostituirla con un collegamento.

## 6. Cosa resta sempre a firma (bottoni Telegram, mai a voce)

- Tutto ciò che esce dalla copia: scrivere nella cartella vera `~/Gas`, toccare servizi (`launchctl`)
  o file di sistema, cancellare fuori dalla copia.
- La rete fuori dall'elenco dei siti permessi (decisione 3 del §8); il `git push` su `main` resta impossibile (lucchetto). Spingere un ramo di Gas e aprire la PR col suo token è la decisione 6.
- Installazioni: `pip install`, `brew`, dipendenze nuove.
- Segreti: `.env`, `~/.config/gas`, Portachiavi. Il modello non li legge mai, nemmeno con la firma
  (come oggi).
- La macchina di sicurezza: cancello, firma, profilo della gabbia, tetti, chiave di arresto. Questi
  cambiano solo con una PR passata dal revisore, dalla verifica esterna e dal secondo passaggio
  di sicurezza (lo lancia M1, CLAUDE.md §3-E); mai applicati da Gas.
- Merge: resta la regola di CLAUDE.md §10.

Libero, senza firma (principio dell'autonomia del 19-10: interno e reversibile): tutto quello che
succede dentro la copia di prova, dentro i tetti.

**La notte.** Oggi valgono due regole: «di notte solo proposte» (R10 della roadmap) e «mai di notte»
per le azioni di `manutenzione` che cambiano Gas (scelta del 9/11). Il lavoro nella copia non le
contraddice: non tocca Gas vero né `main` e produce solo una proposta (il diff), che si firma di
giorno. Fuori dalla copia di notte resta tutto vietato, come oggi.

## 7. Come costruirla (ordine dopo le decisioni del 20-12)

| # | Fetta | Rischio |
|---|---|---|
| 1 | Questa proposta | — |
| 2a | La gabbia: profilo Seatbelt (`scripts/gabbia/gabbia.sb`), utente separato e gruppo condiviso (installatore `scripts/gabbia/installa.sh`, passi per M1 in `scripts/gabbia/LEGGIMI.md`), sonda all'avvio fail-closed (`modules/gabbia`) e riga «Gabbia Mac» nel doctor. Rete ancora chiusa. Nessun comando offerto al modello. | **alto**: fetta di sicurezza |
| 2b | Rete filtrata della decisione 3: proxy «solo elenco» con tetti suoi (`modules/web/proxy.py`, elenco in `modules/gabbia/rete.py`) e la sua porta come unica aperta nel profilo. Lanciatore di root al posto del `*` su `sandbox-exec` (S-2). Sonda con tempo massimo, pulizia dei resti e prova della rete. | **alto**: fetta di sicurezza |
| 3 | Strada B: Gas avvia `claude -p` nella copia, dentro la gabbia (`modules/gabbia/lavoro.py`, `/lavora`), con l'arresto dopo un'ora senza output, `/ferma`, `/blocca` e `/sblocca`, e il tetto dei token. Il diff resta sul Mac con la sua impronta. | **alto**: fetta di sicurezza (revisore, verifica esterna, secondo passaggio di M1) |
| 4 | Diff ed esito all'operatore: le modifiche allegate su Telegram, l'elenco dei file letto da Gas e non dichiarato da chi ha lavorato, un avviso se ci sono caratteri invisibili, la base del confronto mandata da Gas e non presa dalla copia; test nella gabbia come indicazione e CI come prova (§5, regola 4). «Fermati» a voce resta da fare: tocca `modules/voice/`, zona della chat Voce, e va assegnato da M1 | **alto**: fetta di sicurezza |
| 5 | La PR la apre Gas (`modules/gabbia/proposta.py`), con un account GitHub suo e un suo fork (strada (a) del §8). La chiede l'operatore lavoro per lavoro, dopo aver letto le modifiche (`/proponi_…` su Telegram, `python3 gas.py proponi g-… <impronta>` dal terminale): un token codificato apposta passa i controlli automatici, chi legge no (R-1107G-3). In più Gas cerca i segreti anche nelle codifiche comuni, e la PR è uguale byte per byte a quello che l'operatore ha letto: il comando contiene l'impronta. File nascosti, istruzioni per gli agenti, collegamenti, moduli che prendono il posto di altri e file che non si leggono non si propongono (secondo passaggio di M1 sulla #564, S-1; R-1136G-1) | **alto**: tocca i permessi su GitHub |
| 6 | `run_command` di Gas nella gabbia, se serve ancora dopo la strada B | medio |
| 7 | Salvavita del forte al 20% (se vale per tutto Gas, da confermare) e azioni nuove in `manutenzione` alle sue regole del 9/11 | basso |

## 8. Decisioni dell'operatore — DECISE (20-12)

Fonte: chat M1 del 20-12, riportate da M1 a questa sotto-chat. Prevalgono sul resto del documento.

1. **Gabbia**: Seatbelt più utente macOS separato, adesso; quando arriverà il server (R5) si passa lì.
2. **Dove lavora Gas**: solo nella copia.
3. **Rete**: sì, ma filtrata: solo GitHub, registri dei pacchetti e documentazione; il resto bloccato.
4. **Tetti**: nessun tetto per comando né per turno. Unico tetto: al giorno i token al massimo il 20%
   del limite settimanale. Una sola protezione tecnica: un comando fermo più di un'ora senza output
   viene fermato e segnalato.
5. **Chiave di arresto**: `/blocca` e `/sblocca`, più «fermati» a voce.
6. **Dal diff alla PR**: Gas ha un suo token GitHub dedicato che può solo aprire PR (niente merge,
   niente admin); `main` resta col lucchetto e i controlli. Scelta di M1 su delega dell'operatore
   («secondo te qual è il più efficiente e sicuro»).
7. **`manutenzione`** resta com'è (aggiornare e riavviare a firma).
8. **Di notte** lavora forte, solo nella copia.
9. **Strada B** (`claude -p` nella copia): subito.

### Cosa cambia nel disegno e cosa resta da chiudere nelle fette

- **Rete filtrata (3).** Seatbelt filtra per indirizzo e porta, non per nome del sito. Quindi:
  - dentro la gabbia la rete è permessa solo verso una porta locale, quella di un proxy che lascia
    passare solo l'elenco dei siti (GitHub, registri dei pacchetti, documentazione e, per la strada B,
    il servizio di Claude);
  - Gas ha già un proxy filtrante per il web (`modules/web/proxy.py`), da riusare;
  - le altre porte locali (server voce, CRM) restano chiuse;
  - l'elenco dei siti lo scrive la fetta 2 e lo conferma l'operatore;
  - **requisito della fetta 2**: il proxy di oggi non ha un elenco di siti (lascia passare qualunque
    sito pubblico) e ha tetti pensati per il browser (richieste, byte, 60 secondi di vita). Serve una
    modalità «solo elenco» con tetti suoi, adatti a sessioni lunghe di `claude -p` e `pip`, e una
    prova che un sito fuori elenco viene rifiutato. **Fatto nella fetta 2b**, con un controllo in
    più: il nome chiesto dentro il tunnel (SNI) deve essere lo stesso, altrimenti un sito
    dell'elenco ospitato su una rete condivisa aprirebbe la strada a qualunque altro sito dello
    stesso fornitore. Limite che resta (R-1101G-6): dopo il primo messaggio il traffico è cifrato, e
    un fornitore che accetta un'intestazione Host diversa può servire altri suoi siti;
  - **elenco proposto dalla fetta 2b, da confermare dall'operatore** (nomi esatti, in
    `modules/gabbia/rete.py`):
    - GitHub: `github.com`, `codeload.github.com`, `raw.githubusercontent.com`,
      `objects.githubusercontent.com`, `release-assets.githubusercontent.com`
      (`api.github.com` tolto il 27-12 su richiesta di M1: per lavorare non serve);
    - registri: `pypi.org`, `files.pythonhosted.org`, `registry.npmjs.org`;
    - documentazione: `docs.python.org`, `packaging.python.org`, `peps.python.org`,
      `docs.pytest.org`, `docs.github.com`, `developer.mozilla.org`, `nodejs.org`,
      `developer.apple.com`, `www.sqlite.org`, `core.telegram.org`, `code.claude.com`,
      `platform.claude.com`;
    - il servizio di Claude (`api.anthropic.com`) lo aggiunge la fetta 3, solo per i suoi lavori;
  - **limite dichiarato**: il proxy filtra le destinazioni, non i dati. Verso i siti permessi,
    GitHub compreso, l'uscita di dati resta possibile.
- **Installazioni nella copia.** Con la rete verso i registri, scaricare pacchetti nel venv di prova
  diventa possibile. Fuori dalla copia restano a firma (§6). Dentro la copia non è deciso: punto
  aperto per M1.
- **Tetti (4).** Spariscono i tetti per comando, turno e compito e i 200 comandi al giorno del §3.
  Restano:
  - il tetto dei token. Oggi il salvavita del forte è al 25% (#442): va portato al 20% in una fetta
    del motore; da confermare con M1 se vale per tutto Gas o solo per questo lavoro;
  - l'arresto dopo un'ora senza output.

  Punto aperto: un errore (un processo che si moltiplica, memoria che cresce) può bloccare il Mac
  prima dell'ora. Raccomandazione: tenere il limite di processi dell'utente separato e un tetto di
  memoria alto (per esempio metà della RAM) come protezione contro gli errori, non come tetto di
  lavoro. Decide l'operatore.
- **PR col token di Gas (6).** I permessi di GitHub non sanno dire «apri PR ma non mergiare». Per
  aprire una PR serve un ramo sul repo, quindi il permesso di scrivere, e chi può scrivere può anche
  mergiare una PR coi controlli verdi. È il limite già scritto per F5 (revisione di sicurezza #435
  V-1). Due strade per «niente merge» davvero:
  - (a) un account GitHub di Gas separato, con un suo fork: il token scrive solo sul fork e apre PR
    verso `Gasss23/Gas`, che è pubblico, senza permessi sul repo principale. Da verificare come girano
    CI e bot sulle PR da fork;
  - (b) la regola «Restrict updates» su `main` con bypass solo per chi mergia, la stessa decisione 1
    dello stato per F5.

  **Fetta 5: strada (a).** Prima di ogni uso Gas controlla che il token abbia solo il permesso
  `public_repo`, che non possa scrivere su `Gasss23/Gas` e che il fork sia quello giusto; nel dubbio
  non lo usa. Serve un token «classico»: quelli nuovi (fine-grained) non possono aprire PR su un
  repo pubblico di altri (documentazione di GitHub, letta il 27-12). Sulle PR da un fork la CI (`on:
  push`) e il bot (solo PR dello stesso repo) non girano, quindi i controlli obbligatori di `main`
  mancano e non si può mergiare così com'è: un agente la riprende in un ramo del repo con la catena
  di sempre, dopo aver letto il diff su GitHub e senza eseguirlo sul Mac (`scripts/gabbia/LEGGIMI.md`):
  chi la riprende ha più permessi della gabbia. Il token si crea solo dopo il merge della fetta 5.
  **Requisito della fetta 5**
  (bot su 5e265df0): il token GitHub di Gas lo usa solo il kernel, fuori dalla gabbia, mai visibile
  all'utente separato; il kernel applica il diff con l'impronta in un suo clone e da lì spinge il
  ramo, senza aprire né scrivere file della copia (regole 1 e 2 del §5).
- **Strada B subito (9).** Claude Code ha una shell vera e programma meglio del giro di Gas: per lo
  sviluppo può prendere il posto di `run_command`. Gira dentro la stessa gabbia, come utente
  separato, con la rete filtrata che lascia passare anche il servizio di Claude. Punti da chiudere:
  - le credenziali di Claude per l'utente separato: quelle dell'operatore stanno nella sua home e nel
    Portachiavi, che la gabbia vieta;
  - **rischio residuo dichiarato**: con `claude -p` e la sua shell il token di Claude sta dentro la
    gabbia, leggibile dal codice che ci gira (anche da pacchetti scaricati dai registri) e inviabile
    ai siti permessi, a cominciare dal servizio di Claude stesso. È un'eccezione al §6 («segreti: il
    modello non li legge mai»). Requisito della fetta 3: un token dedicato solo a questo uso,
    revocabile e ruotato, mai quello dell'operatore. **Fetta 3**: è un token di `claude setup-token`
    in `~/.config/gas/claude_gabbia_token`; arriva a Claude dall'ingresso del comando, mai dagli
    argomenti né da un file della copia. La documentazione ufficiale (letta il 26-12) dice che dura un
    anno e che per l'uso normale basta `api.anthropic.com`; **non** dice come revocare un singolo
    token: da verificare nelle impostazioni dell'account prima di crearlo;
  - le regole d'uso dell'abbonamento, da riverificare sulla pagina ufficiale (CLAUDE.md §2).
- **Firma prima della PR (§5, punto 5) e merge.** Con la decisione 6 la PR la apre Gas. CLAUDE.md
  §10 fa mergiare da solo all'agente di sviluppo le PR col verdetto pulito del bot (e dal 17-12
  anche con sole note basse): una PR scritta da Gas con la strada B (shell vera e rete) poteva
  arrivare su `main` senza nessuna persona nel giro. **Fetta 5**: la persona c'è prima della PR, che
  parte solo dal comando dell'operatore dopo che ha letto le modifiche; e da sola quella PR non si
  può mergiare, perché viene da un fork. **Resta da confermare dall'operatore**: quando un agente la
  riprende in un ramo del repo, il merge va al «mergia» dell'operatore anche col verdetto pulito.
  Oggi nessuna regola lo impone: va scritta in CLAUDE.md §10 (e, se la si vuole nel codice, in
  `gasmerge` e nel titolo del bot). Resta la regola 4 del §5: l'impronta del diff mostrato
  all'operatore, e i test nella gabbia come indicazione (conta la CI).
- **Notte (8).** Il lavoro resta solo nella copia. Con la decisione 6 però spingere un ramo e aprire
  una PR è un'azione fuori dalla copia. **Requisito della fetta 5**: di notte Gas può spingere il
  suo ramo e aprire PR, al massimo 10 a notte come in R10 («di notte solo proposte»); il merge non è
  mai di notte e resta all'operatore (regola delle PR di Gas qui sopra). Il tetto va confermato
  dall'operatore. **Fetta 5**: per ora Gas non apre PR da solo, né di giorno né di notte: le chiede
  l'operatore. L'apertura automatica (e il suo tetto) è una decisione a parte.

### Dati del Mac (verificati da M1 via Remote Control il 20-12)

macOS 27.2.1, processore Apple (arm64), `/usr/bin/sandbox-exec` presente.

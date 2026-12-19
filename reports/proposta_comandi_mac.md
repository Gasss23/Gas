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

**Raccomandazione: A (Seatbelt) subito, con i tetti del §3 e la copia di lavoro del §5. B come
rinforzo quando l'operatore ha 10 minuti da amministratore. C solo se un giorno Apple toglie
Seatbelt o serve più isolamento.** A è l'unica che non chiede installazioni, ed è lo stesso tipo di
gabbia che usano gli agenti a riga di comando sul Mac.

### Profilo della gabbia (A)

- **Si parte da «tutto vietato»** e si apre solo il necessario:
  - **lettura**: la copia di lavoro, il Python del venv di Gas (`~/Gas/.venv`, in sola lettura) e le
    librerie di sistema che servono a Python e a git;
  - **scrittura**: SOLO la copia di lavoro e una cartella temporanea sua.
- **Sempre vietati, anche in lettura**:
  - la cartella vera `~/Gas`, salvo il venv; lì stanno `.env`, `.gas_memory.db`, `.gas_history.json`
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

Seatbelt non limita le risorse. I tetti li mette il codice di Gas, che lancia ogni comando in un
**gruppo di processi suo** e lo uccide tutto insieme (figli e nipoti compresi) quando sfora.

| Tetto | Proposta | Come |
|---|---|---|
| Tempo per comando | 60 s di base, 15 minuti per i test (la suite del kernel ne chiede alcuni) | orologio del kernel, poi uccisione del gruppo |
| CPU per comando | uguale al tempo | limite del sistema (`RLIMIT_CPU`) |
| Memoria per comando | 2 GB in tutto il gruppo | misura ogni mezzo secondo e uccisione: su macOS i limiti di memoria del sistema non sono affidabili |
| Processi per comando | 64 nel gruppo | misura e uccisione; con l'utente separato (B) anche il limite del sistema |
| File scritti | 100 MB a file, 2 GB per la copia | limite del sistema (`RLIMIT_FSIZE`) e controllo della cartella |
| Uscita al modello | 20 000 caratteri; il resto in un file della copia | taglio nel kernel |
| Comandi per turno | 5 (dentro il tetto di 10 giri di `run_turn`) | contatore del turno |
| Comandi per compito | 30, dentro l'ora massima del compito in sottofondo | contatore del compito |
| Al giorno | 200 comandi o 2 ore di CPU in tutto | conto in un file protetto dal cancello (livello 3), come il tetto della voce |

**Contro i cicli infiniti:** lo stesso comando con lo stesso esito 3 volte di fila ferma il compito.
Gas manda «mi sono fermato: il comando X dà sempre l'errore Y». Restano i salvavita che ci sono già:
il tetto del forte (25% del limite settimanale al giorno), le 10 chiamate per turno e l'ora per compito.

Rischio residuo dichiarato: una «fork bomb» molto veloce può superare i 64 processi tra due misure.
La ferma il tetto di CPU, e del tutto l'utente separato (B).

## 4. La chiave di arresto

1. **File STOP**: se esiste `~/Gas/STOP`, nessun comando parte e quello in corso viene ucciso entro un
   secondo. L'operatore lo crea con un comando:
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

1. **Copia pulita**: il kernel (non il modello) fa una copia locale del repo:
   ```
   git clone ~/Gas ~/Gas-prove/<id>
   ```
   - niente rete, niente `.env` (non è nel repo), nessuna scrittura nella cartella vera;
   - una cartella per compito; si cancella dopo 7 giorni o dopo la firma.
2. **Modifiche solo nella copia**: `write_file` e i comandi possono scrivere solo lì.
3. **Prova nella gabbia**: Gas lancia i test con il Python del venv, legge l'esito, corregge e
   riprova, sempre dentro i tetti.
4. **Esito all'operatore** (Telegram, e a voce una frase corta):
   - cosa ha cambiato, in parole semplici;
   - quali test passano o falliscono;
   - il diff vero, allegato o in un file della copia.
5. **Firma**: solo col sì dell'operatore il diff diventa una PR, e passa dalla catena di sempre
   (revisore, CI, bot, verifica esterna). Il codice vero del Mac cambia solo col merge e il
   `git pull`, come oggi. Come arriva alla PR lo decide l'operatore (decisione 6).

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

## 7. Come costruirla (dopo le decisioni)

| # | Fetta | Rischio |
|---|---|---|
| 1 | Questa proposta | — |
| 2 | Profilo Seatbelt e sonda all'avvio, doctor che dice OK o KO. Nessun comando offerto al modello. Prova sul Mac con l'operatore. | basso |
| 3 | Copia di prova, `run_command` nella gabbia con una lista minima: Python del venv con pytest; `git status`, `diff` e `log` nella copia. Più tetti e chiave di arresto. | **alto**: fetta di sicurezza, con revisore, verifica esterna e secondo passaggio |
| 4 | `write_file` confinato alla copia, diff ed esito all'operatore, firma | medio |
| 5 | Dal diff firmato alla PR (secondo la decisione 6) | medio |
| 6 | Se servono: strumenti fissi in Python per lo stato del Mac (servizi di Gas accesi, spazio disco, ultime righe dei log), invece di comandi di sistema liberi | basso |

## 8. Decisioni che spettano all'operatore

1. **Gabbia**: Seatbelt (raccomandato), oppure macchina virtuale Linux. Poi più avanti l'utente
   separato come rinforzo: sì o no?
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
7. **Comandi fuori dalla copia** (stato dei servizi, riavvio di un servizio di Gas):
   - strumenti fissi in Python (raccomandato);
   - il riavvio dei servizi di Gas libero o a firma?
8. **Quando**: anche di notte e nei compiti in sottofondo, dentro i tetti (raccomandato), oppure solo
   con l'operatore sveglio.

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

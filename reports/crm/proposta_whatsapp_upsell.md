# Proposta — invio WhatsApp in autonomia e messaggio di upsell (da rivedere insieme)

> 19 dicembre 2026, chat CRM, dopo la decisione 29 (`decisioni.md`). È una PROPOSTA: niente è costruito. Nessun dato di clienti in questo file.

## 1. Il flusso proposto

1. **Chi scrivere.** Ogni giorno, dopo l'aggiornamento dei profitti, il CRM sceglie i clienti «caldi» (decisione 28: subito dopo un risultato positivo). Restano fuori: chi ha scritto STOP, chi è appena entrato (decisione 9), chi ha ricevuto una proposta da poco, chi è in perdita (decisione 3).
2. **La lista su Telegram** (aggiornato il 20-12, decisioni 32 e 33). Gas manda all'operatore UN messaggio con, per ogni cliente, numero d'ordine, nome e proposta (servizio nuovo, aumento o presentazione): **niente telefono, niente cifre, niente testo**. In lista vanno solo i messaggi che usano un **modello già approvato** dall'operatore (sezione 3): il testo lo conosce già, cambiano solo nome, servizio e risultato. I testi che non vengono da un modello approvato (riscritti con Claude Opus da `modules/crm/scrittore.py` o corretti a mano) **non vanno nella lista**: si approvano uno per uno nella scheda del CRM, come oggi (decisione 7), dove l'operatore li vede per intero, cifre comprese. Motivo: per quei testi il filtro delle parole vietate si può aggirare e la tutela vera è leggere il messaggio, e le cifre dei clienti non devono passare da Telegram. Telegram vede i nomi dei clienti (decisione 33).
3. **La risposta dell'operatore** (decisione 32): sotto la lista tre bottoni, «Va bene» (partono tutti), «Non va bene» (non parte niente), «Modifica» (togliere qualcuno prima dell'invio). Se non arriva una risposta non parte niente.
4. **L'invio.** Dipende dal canale (sezione 2). In ogni caso **a scaglioni** (decisione 4, ancora in vigore): non tutti insieme ma pochi alla volta, con una pausa fra un messaggio e l'altro, per non farsi bloccare il numero. Nessun tetto fisso al giorno («solo quelli che servono», decisione 30); la pausa la sceglie l'agente; con la A Gas manda i link in gruppetti, con la B il CRM li spedisce da solo con lo stesso ritmo.
5. **Dopo.** Il CRM segna chi ha ricevuto il messaggio e chi ha risposto; chi scrive STOP non riceve più nulla.

## 2. Il canale: cosa si può fare davvero

| Canale | Autonomo? | Note |
|---|---|---|
| **A. Gas apre WhatsApp sul Mac** (link `wa.me` / `whatsapp://` col testo già scritto; il link esiste già in `messaggi.py`) | Quasi: l'operatore preme solo Invio | Gratis, numero di sempre, nessun rischio. Quando l'operatore è al Mac, dopo il «Va bene» Gas apre WhatsApp (installato sul Mac, controllato il 22-12) sulla chat del cliente col messaggio già scritto, uno alla volta e a scaglioni; l'operatore rilegge e preme Invio. Variante «Gas preme anche Invio»: va contro i termini di WhatsApp (sotto), sconsigliata. |
| **B. API ufficiale di WhatsApp Business** (Cloud API di Meta) | Sì, del tutto | Servono: un portfolio Meta Business (la verifica dell'attività è facoltativa e alza i limiti), un numero collegato all'API, **modelli di messaggio approvati da Meta** per i messaggi che partono da noi (categoria marketing, **a pagamento per ogni messaggio**, prezzo per paese) e il **consenso** del cliente a ricevere messaggi. Chi blocca i messaggi marketing non li riceve. |
| **C. Gas comanda l'app WhatsApp sul Mac e preme Invio da solo** (o WhatsApp Web) | Sì, del tutto | Gratis, numero di sempre. **Va contro i termini di WhatsApp** (sotto): con pochi messaggi a clienti che conoscono l'operatore il rischio è basso ma non zero, e se WhatsApp se ne accorge può bloccare il numero di sempre, con dentro tutti i clienti. Il Mac deve essere acceso e sbloccato, con WhatsApp aperto. Si costruisce solo se l'operatore accetta questo rischio per scritto. |

**Politica di WhatsApp per la B: verificata il 20-12 sulla pagina ufficiale** (whatsappbusiness.com/policy, «Last updated: September 23, 2026»). Il trading e il copy trading **non sono nell'elenco dei vietati**: la guida di terzi (respond.io) che diceva il contrario non trova conferma. Sono vietati, tra gli altri: «Real, virtual, or fake currency, including ICOs and binary options» (quindi niente cripto né opzioni binarie nei messaggi) e i modelli di business che Meta giudica «fraudulent, misleading … or exert undue pressure on targeted groups». I «settori regolamentati» con paesi ammessi sono gioco d'azzardo online, farmaci da banco e alcol: il trading non c'è. **Zona grigia**: la voce «real currency» potrebbe essere letta da Meta come forex; Meta approva o rifiuta i modelli di messaggio a sua discrezione. Prudenza: i modelli parlano del servizio (copy trading sul conto del cliente), mai di comprare o vendere valute, cripto o opzioni binarie. **Regole da rispettare** (stessa pagina): si scrive solo a chi ha dato il numero e il **consenso** a ricevere messaggi da noi, con il nome dell'attività detto chiaramente (il metodo lo sceglie l'attività, nel rispetto delle leggi: per esempio una riga nel contratto o un messaggio di conferma); le conversazioni si aprono solo con **modelli approvati**; fuori dalle 24 ore dall'ultimo messaggio del cliente solo modelli; chi chiede di smettere va tolto subito (la riga STOP c'è già); serve sempre un modo per parlare con una persona; ogni messaggio ha un **costo** secondo il listino di Meta.

**Scelta dell'operatore (23-12, decisione 38)**: invio **tutto automatico**, con un solo ok per tutta la lista, poi Gas manda i messaggi uno dopo l'altro, a scaglioni («no meglio se fa tutto in automatico. piuttosto do l'ok io a tutti insieme e li manda lui o tu man mano»). La A (Invio premuto dall'operatore) è scartata. Restano due strade automatiche, sceglie l'operatore: la **C** (gratis, contro i termini di WhatsApp, rischio di blocco del numero di sempre) o la **B** (API di Meta: nessun rischio di blocco, ma pochi centesimi per ogni messaggio di marketing, un numero nuovo e la configurazione della guida `guida_whatsapp_api.md`; la tariffa esatta per l'Italia è nel calcolatore della pagina ufficiale dei prezzi, che la chat CRM non riesce a leggere da qui). **Il divieto nei termini**: i termini di WhatsApp per l'Europa (in vigore dal 17-08-2026) vietano di usare il servizio «through automated or other means … in impermissible or unauthorized manners»; un invio automatico dall'app non è autorizzato.

## 3. Il messaggio di upsell (servizio in più)

> Rifatto il 22-12 su richiesta dell'operatore («rifalli usando gli insegnamenti di Jordan Belfort»), dal suo metodo di vendita della «linea dritta» (*Straight Line*), per come è noto pubblicamente: non da un testo del libro, che la chat CRM non ha.

### Principi presi dal metodo (solo le parti oneste)

1. **Apertura sicura**: nei primi secondi il cliente deve sentire una persona sicura, preparata, che sa di cosa parla. Si parte dal suo risultato vero, con entusiasmo.
2. **Le tre certezze**: il cliente compra quando è sicuro di tre cose: il servizio, la persona che glielo propone, l'attività che c'è dietro. Ogni testo ne rinforza almeno una («seguo il tuo conto da vicino», «ci credo davvero»).
3. **Domande prima di proporre** (*intelligence gathering*): si chiede che cosa vuole il cliente, così la proposta risponde a un suo bisogno e non a un nostro.
4. **Soglia d'azione bassa**: il passo chiesto è piccolissimo e senza rischio (una pagina da leggere, 10 minuti al telefono, «se non fa per te chiudiamo lì»).
5. **Chiusura con due alternative, ma con la porta aperta** (il testo che la usava è stato scartato dall'operatore il 23-12): «martedì, giovedì o un altro giorno?» invece di «ti va?». Nel metodo originale è una chiusura che dà per scontato il sì: qui c'è sempre la via d'uscita, e il punto va fatto rivedere all'esperto.
6. **Momento giusto**: subito dopo un risultato positivo (decisione 28).

**Cosa NON si prende dal metodo**: pressione, insistenza, urgenza finta, promesse di guadagno. Lo vietano le regole già in vigore (`messaggi.py`, filtro di `scrittore.py`, decisione 3), le regole sulla promozione finanziaria (controllo dell'esperto, come la regola 9 del §10 di `reports/funnel/piano_editoriale_luca.md`) e la politica di WhatsApp («exert undue pressure»). In fondo il CRM aggiunge sempre la nota sul rischio (salvo che l'operatore la spenga impostando `GAS_CRM_NOTA_RISCHIO` vuota) e la riga STOP. Costi e rischi del servizio nuovo si dicono sempre. Regole proposte in più (dal 19-12, da approvare): niente leva sulla paura, niente confronti con i numeri di altri clienti, riprova sociale solo con un dato del CRM che la prova. **Attenzione per l'esperto**: frasi che suonano come un consiglio personale d'investimento («fa al caso tuo», «per il tuo profilo») possono contare come consulenza; nei testi sono state attenuate, ma il controllo va fatto prima dell'uso.

### Tre testi (testi 1 e 2 approvati dall'operatore il 23-12, testo 3 suo; decisione 37)

Segnaposto come nel CRM: {nome}, {periodo} («a novembre» / «questo mese»), {risultato} («hai chiuso a +1.234 €»). Il nome del servizio non compare: per il cliente «Oro» o «Forex» da soli non dicono niente (operatore, 23-12), quindi il servizio nuovo è «un servizio tutto nuovo». Quale servizio proporre lo sa il CRM e lo mostra nella lista da approvare. Tutti cominciano con «Ciao» (regola di Meta sulle variabili all'inizio, guida passo 7).

**Testo 1 — apertura sicura, certezze, passo piccolo**
> Ciao {nome}! {periodo} {risultato}: bel lavoro, e il merito è anche tuo che ci hai creduto dall'inizio. Ti scrivo per una cosa precisa: c'è un servizio tutto nuovo di cui volevo parlarti di persona, visto che seguo il tuo conto da vicino. Non ti chiedo di decidere niente: ti mando una pagina con come funziona, quanto serve per partire, costi e rischi, e la guardi quando vuoi. Te la mando?

**Testo 2 — una domanda per capire che cosa vuole**
> Ciao {nome}, ti faccio una domanda veloce, così capisco se ha senso parlartene: preferisci tenere tutto com'è o ti interessa affiancare qualcosa a quello che hai già? Te lo chiedo perché {periodo} {risultato} e c'è un servizio tutto nuovo che vorrei raccontarti, con costi e rischi. Rispondimi anche con una parola e ti dico come funziona, senza impegno.

**Testo 3 — dell'operatore, informale** (il testo 3 alla Belfort, con la chiusura «martedì o giovedì?», è scartato)
> Ciao {nome}, come stai? Ho visto che {periodo} {risultato}: bene, sono contento! Ascolta, c'è una nuova opportunità di mercato che si sta rivelando veramente molto interessante. Ti va se te ne parlo? Ti spiego tutto, costi e rischi compresi.

L'ultima frase («Ti spiego tutto, costi e rischi compresi») è aggiunta dalla chat CRM per la regola «costi e rischi si dicono sempre» (sopra). **Per l'esperto**: «si sta rivelando veramente molto interessante» fa pensare a un buon andamento; da controllare insieme agli altri prima dell'uso. In fondo il CRM aggiunge sempre la nota sul rischio e la riga STOP.

**Come capire quale funziona**: il CRM può segnare per ogni testo quante risposte e quanti «sì» arrivano; dopo qualche settimana si tiene il migliore. Da costruire insieme alla lista.

## 4. Da decidere insieme

1. ~~I tre testi nuovi~~: approvati il 23-12 (decisione 37, sezione 3). Restano i modelli già in `messaggi.py`: cosa cambiare, cosa togliere; i tre testi entrano in `messaggi.py` con la fetta dell'invio. Una volta approvati sono i modelli fissi del CRM e possono andare nella lista; prima dell'approvazione non vanno nella lista e i loro messaggi si approvano uno per uno nella scheda del CRM.
2. **Canale** (23-12, decisione 38): invio tutto automatico dopo un solo ok sulla lista (bottoni su Telegram, decisione 32). Da scegliere: C (gratis, con il rischio di blocco del numero) o B (API, a pagamento).
3. ~~Nomi su Telegram~~: sì (decisione 33), solo nome e proposta. *Quanti messaggi al giorno: «solo quelli che servono» (decisione 30); la pausa degli scaglioni la sceglie l'agente.*
4. ~~Verifica della politica di WhatsApp per la B~~: fatta il 20-12 (sezione 2). Restano: il numero da usare (passo 0 della guida) e il testo per chiedere il consenso ai clienti.

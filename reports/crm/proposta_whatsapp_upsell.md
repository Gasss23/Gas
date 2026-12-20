# Proposta — invio WhatsApp in autonomia e messaggio di upsell (da rivedere insieme)

> 19 dicembre 2026, chat CRM, dopo la decisione 29 (`decisioni.md`). È una PROPOSTA: niente è costruito. Nessun dato di clienti in questo file.

## 1. Il flusso proposto

1. **Chi scrivere.** Ogni giorno, dopo l'aggiornamento dei profitti, il CRM sceglie i clienti «caldi» (decisione 28: subito dopo un risultato positivo). Restano fuori: chi ha scritto STOP, chi è appena entrato (decisione 9), chi ha ricevuto una proposta da poco, chi è in perdita (decisione 3).
2. **La lista su Telegram.** Gas manda all'operatore UN messaggio: numero d'ordine nella lista (serve per «sì tranne 2, 5»), nome, proposta (servizio nuovo, aumento o presentazione) e il testo. Oggi i testi nascono in tre modi: modelli fissi del CRM (`modules/crm/messaggi.py`), riscrittura con Claude Opus a richiesta (`modules/crm/scrittore.py`) e correzione a mano dell'operatore. Per i testi riscritti o corretti il filtro delle parole vietate è una rete che si può aggirare e la tutela vera è l'approvazione del messaggio (lo dice `scrittore.py`): quindi nella lista i testi dai modelli fissi possono comparire solo con l'inizio (i modelli si approvano una volta, al punto 1 della sezione 4: vale anche per i modelli già in `messaggi.py`; finché un modello non è approvato, il suo testo compare per intero), mentre quelli riscritti o corretti compaiono **per intero e segnati** («riscritto» / «corretto»). Un «sì» alla lista vale solo per testi che l'operatore ha visto per intero o come modello approvato. Telegram vede i nomi dei clienti: la decisione 18 lo accetta solo in modo implicito (comandi del CRM via Telegram, con la firma che mostra per esteso cosa cambierà), quindi va confermato esplicitamente insieme alla lista (sezione 4); il telefono del cliente nella lista NON compare.
3. **La risposta dell'operatore.** «sì» = tutti; «sì tranne 2, 5»; «no». Una sola risposta per tutta la lista. Se non arriva una risposta non parte niente.
4. **L'invio.** Dipende dal canale (sezione 2). In ogni caso **a scaglioni** (decisione 4, ancora in vigore): non tutti insieme ma pochi alla volta, con una pausa fra un messaggio e l'altro, per non farsi bloccare il numero. Nessun tetto fisso al giorno («solo quelli che servono», decisione 30); la pausa la sceglie l'agente; con la A Gas manda i link in gruppetti, con la B il CRM li spedisce da solo con lo stesso ritmo.
5. **Dopo.** Il CRM segna chi ha ricevuto il messaggio e chi ha risposto; chi scrive STOP non riceve più nulla.

## 2. Il canale: cosa si può fare davvero

| Canale | Autonomo? | Note |
|---|---|---|
| **A. Link pronti** (`wa.me` con il testo già scritto, esiste già) | Quasi: un tocco per cliente | Funziona da subito, nessun costo, nessun rischio per il numero. Dopo il «sì» Gas manda i link a scaglioni (sezione 1, punto 4); l'operatore apre ciascun link e preme invio. |
| **B. API ufficiale di WhatsApp Business** (Cloud API di Meta) | Sì, del tutto | Servono: account Meta Business verificato, un numero collegato all'API, **modelli di messaggio approvati da Meta** per i messaggi che partono da noi (categoria marketing, **a pagamento per ogni messaggio**, prezzo per paese) e il **consenso** del cliente a ricevere messaggi. Chi blocca i messaggi marketing non li riceve. |
| **C. Programma che comanda WhatsApp Web** | Sì | **Sconsigliato**: va contro i termini di WhatsApp; rischio di blocco del numero, con dentro tutti i clienti. Non lo costruisco. |

**Politica di WhatsApp per la B: verificata il 20-12 sulla pagina ufficiale** (whatsappbusiness.com/policy, «Last updated: September 23, 2026»). Il trading e il copy trading **non sono nell'elenco dei vietati**: la guida di terzi (respond.io) che diceva il contrario non trova conferma. Sono vietati, tra gli altri: «Real, virtual, or fake currency, including ICOs and binary options» (quindi niente cripto né opzioni binarie nei messaggi) e i modelli di business che Meta giudica «fraudulent, misleading … or exert undue pressure on targeted groups». I «settori regolamentati» con paesi ammessi sono gioco d'azzardo online, farmaci da banco e alcol: il trading non c'è. **Zona grigia**: la voce «real currency» potrebbe essere letta da Meta come forex; Meta approva o rifiuta i modelli di messaggio a sua discrezione. Prudenza: i modelli parlano del servizio (copy trading sul conto del cliente), mai di comprare o vendere valute, cripto o opzioni binarie. **Regole da rispettare** (stessa pagina): si scrive solo a chi ha dato il numero e il **consenso** a ricevere messaggi da noi, con il nome dell'attività detto chiaramente (il metodo lo sceglie l'attività, nel rispetto delle leggi: per esempio una riga nel contratto o un messaggio di conferma); le conversazioni si aprono solo con **modelli approvati**; fuori dalle 24 ore dall'ultimo messaggio del cliente solo modelli; chi chiede di smettere va tolto subito (la riga STOP c'è già); serve sempre un modo per parlare con una persona; ogni messaggio ha un **costo** secondo il listino di Meta.

**Raccomandazione.** Partire con la **A dentro il flusso nuovo** (lista su Telegram + sì/no + link a scaglioni, sezione 1, punto 4): metà del lavoro dell'operatore sparisce subito e nulla rischia il numero. La politica permette la B (sopra), con consenso dei clienti, modelli approvati da Meta e un costo per messaggio: quando l'operatore vuole, si prepara l'accesso API con una guida passo passo (decisione 16) e i link diventano invii automatici, senza cambiare il resto.

## 3. Il messaggio di upsell (servizio in più)

### Leve usate (oneste)

1. **Momento giusto**: subito dopo un risultato positivo, quando il cliente è contento (decisione 28).
2. **Personale e concreto**: il suo nome e il suo risultato vero, niente frasi da volantino.
3. **Coerenza**: si riconosce che la sua scelta di partire è stata buona, e da lì si propone di conoscere un altro servizio. Il servizio nuovo resta un servizio distinto, con costi, commissioni e rischi propri, detti chiaramente nel riepilogo.
4. **Reciprocità**: prima si offre qualcosa (un riepilogo preparato per lui), poi si chiede.
5. **Richiesta piccola**: non «vuoi comprare?» ma «te lo mando?» o «5 minuti?». Un sì piccolo è facile da dare.
6. **Libertà di scelta**: «decidi tu, con calma». Toglie la sensazione di pressione, che fa dire no.
7. **Riprova sociale, solo se provata**: una frase come «diversi clienti che seguo hanno già affiancato un secondo servizio» si aggiunge SOLO quando il CRM la prova con un suo dato (quanti clienti hanno davvero due servizi attivi, dalle posizioni registrate) e solo sopra una soglia da decidere; senza quel dato resta fuori. Le richieste spontanee dei clienti il CRM non le registra, quindi frasi come «mi chiedono…» non si usano.

**Vietato.** Già in vigore: promettere guadagni, urgenza o scarsità finte («ultimi posti», «solo oggi») (`messaggi.py` e filtro di `scrittore.py`), messaggi legati alle perdite (decisione 3 e filtro di `scrittore.py`); in automatico restano sempre la riga STOP e la nota sul rischio, salvo che l'operatore la spenga impostando `GAS_CRM_NOTA_RISCHIO` vuota (nei testi neutri senza numeri non c'è). Regole nuove proposte qui, da approvare: niente leva sulla paura, niente confronti con i numeri di altri clienti. Prima di usarli: controllo dell'esperto di promozione finanziaria (come la regola 9 del §10 di `reports/funnel/piano_editoriale_luca.md`).

### Tre testi da rivedere

Segnaposto come nel CRM: {nome}, {periodo} («a novembre» / «questo mese»), {risultato} («hai chiuso a +1.234 €»), {profitto}, {servizio_attuale}, {servizio_nuovo}.

**Testo 1 — primo messaggio (coerenza + reciprocità)**
> Ciao {nome}! 👋 {periodo} con {servizio_attuale} {risultato}: una bella soddisfazione, e il merito è anche tuo che hai deciso di partire. Dopo un periodo così è un buon momento per conoscere anche un secondo servizio. Se ti va ti preparo un riepilogo di {servizio_nuovo} (come lavora, capitale di partenza, costi e rischi): lo leggi con calma e decidi tu. Te lo mando qui?

(La frase di riprova sociale della leva 7 si aggiunge solo col dato del CRM che la prova.)

**Testo 2 — secondo messaggio (riepilogo già pronto + due strade)**
> Ciao {nome}, ho guardato i tuoi numeri: {periodo} {risultato} 💪 Ti ho preparato due righe su come {servizio_nuovo} si affiancherebbe a quello che hai già, con costi e rischi, solo per avere il quadro, senza impegno. Preferisci che te le mandi qui o ne parliamo 5 minuti al telefono?

**Testo 3 — terzo messaggio (diretto e personale)**
> {nome}, te lo dico da chi segue il tuo conto ogni giorno: {servizio_attuale} sta lavorando bene per te ({profitto} {periodo}). Credo che {servizio_nuovo} possa completarlo, ma prima voglio capire se fa per te. 10 minuti questa settimana? Scegli tu giorno e ora.

**Come capire quale funziona**: il CRM può segnare per ogni testo quante risposte e quanti «sì» arrivano; dopo qualche settimana si tiene il migliore. Da costruire insieme alla lista.

## 4. Da decidere insieme

1. I tre testi nuovi e i modelli già in `messaggi.py`: cosa cambiare, cosa togliere. Una volta approvati sono i modelli fissi del CRM; prima, nella lista compaiono per intero.
2. ~~Partire con la A~~: superato il 20-12, l'operatore vuole subito l'invio automatico con l'API di Meta (decisione 34, guida in `guida_whatsapp_api.md`). L'approvazione è a bottoni su Telegram: «Va bene», «Non va bene», «Modifica» (decisione 32).
3. ~~Nomi su Telegram~~: sì (decisione 33), solo nome e proposta. *Quanti messaggi al giorno: «solo quelli che servono» (decisione 30); la pausa degli scaglioni la sceglie l'agente.*
4. ~~Verifica della politica di WhatsApp per la B~~: fatta il 20-12 (sezione 2). Restano: il numero da usare (passo 0 della guida) e il testo per chiedere il consenso ai clienti.

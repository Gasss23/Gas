# CRM — decisioni dell'operatore

> Fonte unica delle scelte sul CRM. Ogni voce: data, decisione, cosa cambia nel codice.
> Guida d'uso: `reports/crm/guida.md`. Domande ancora aperte: `reports/crm/domande.md`.

## 17 novembre 2026 — richiesta iniziale

- Un CRM con l'elenco ordinato dei clienti, i servizi in cui sono, quanto hanno guadagnato.
- Obiettivo: monetizzare e diversificare lo stesso cliente su più servizi (o, se non vuole un altro servizio, aumentare il capitale di quello che ha).
- Il CRM «legge se stesso»: trova da solo chi contattare e prepara il messaggio.
- Si propone solo a chi ha già fatto i primi pagamenti (è contento).
- Stile: intuitivo, molto bello, futuristico («tipo Jarvis»: approvato dall'operatore dopo la prima bozza).

## 17 novembre 2026 — risposte dopo la prima bozza

1. **Messaggi a singoli clienti**, con spunte per scegliere tutti, alcuni o nessuno. → selezione nella scheda Clienti e invio controllato.
2. **Niente raffiche**: un solo follow-up al mese per cliente, con un messaggio convincente e ben studiato, di solito dopo un profitto. Il follow-up si può togliere cliente per cliente. I servizi da consigliare saranno uno o due dedicati (probabilmente una «sala segnali» o un «copyflip»). → tetto di 1 messaggio ogni 30 giorni, interruttore «follow-up mensile» nella scheda cliente, servizi segnati «da consigliare».
3. **Nessun avviso ai clienti per drawdown o perdite**: creerebbe ansia inutile; le perdite sono normali nel trading. → il CRM non manda mai messaggi legati alle perdite; le proposte partono solo dopo un profitto.
4. **WhatsApp Business**: l'operatore ce l'ha. → invio a scaglioni per non farsi bloccare; l'invio automatico vero richiede l'API di WhatsApp Business (vedi domande).
5. **File dedicati dentro Gas, un minimo separati**: documenti del progetto in `reports/crm/`, dati dei clienti in un file solo del CRM (`.gas_memory_crm.db`), non più dentro la memoria di Gas.
6. *(Servizi e commissioni: domanda riformulata, vedi `domande.md`.)*
7. **Invio da solo, ma all'inizio con controllo e autorizzazione dell'operatore** per ogni messaggio *(dal 19-12 l'approvazione è sulla lista intera: vedi 29)*. → resta il click «Approva»; la modalità automatica si accende dopo, quando l'operatore lo decide.
8. **Le chat devono sapere dei problemi del progetto** (lacuna segnalata: il blocco della CI l'operatore l'ha saputo da un'altra chat). → vedi domande e `reports/stato_progetto.md`.
9. **Massima riservatezza**: i dati dei clienti non devono MAI finire ai modelli gratuiti; i lavori sui clienti solo con modelli almeno Opus. Attenzione a non scrivere a un cliente appena entrato. → Gas riconosce i clienti del CRM e manda quei messaggi solo al cervello forte (R-803-4 chiusa); i testi per i clienti li scrive Claude Opus; anzianità minima prima della prima proposta.

## 18 novembre 2026 — risposta alla domanda 3 e note della verifica esterna

10. **SOLO Opus anche nella chat di Gas** quando si parla di clienti: «SOLO opus in chat, anche se tanto risponderà in modo predefinito, la conversazione completa la lascia a me». → ogni chiamata del cervello forte con dati di clienti nella conversazione usa Claude Opus (`GAS_MODEL_CLAUDE_CLIENTI`, default Opus), anche nei turni `/forte`, quando i dati arrivano a metà turno e nella riflessione di fine conversazione. Se il modello configurato non è Opus, Gas si ferma e lo dice: mai un modello minore. Il resto della chat (senza clienti) resta col modello forte normale (oggi Sonnet), che riceve la memoria di Gas in versione anonima, senza nomi dei lead (R-810-1): i dati dei clienti li vede solo Opus. La conversazione vera col cliente la fa l'operatore.
11. **Note della verifica esterna #381 (3° giro) sistemate subito**: filtro delle parole vietate che non si aggira con spazi o caratteri invisibili; avviso «⚠ ATTENZIONE» quando si sceglie a mano un cliente appena entrato, senza pagamenti, col follow-up spento o nel mese in perdita (non blocca: decide l'operatore); il nome del modello Opus nel file unico dei modelli (`brains/model_ids.py`).

## 19 novembre 2026 — dopo la prima prova sul Mac

12. **Se il Mac si rompe non si deve perdere il gestionale**: copia di sicurezza anche su **iCloud Drive** (scelta dell'operatore). → copia giornaliera CIFRATA con una password dell'operatore (`GAS_CRM_BACKUP_PASSWORD`), mai in chiaro, e comando `ripristina`.
13. **Niente spese per un server solo per il CRM** («non vorrei spendere soldi per un crm»). → per ora resta sul Mac con la copia su iCloud; il CRM andrà sul server di Gas quando arriva (R5, che serve comunque a Gas), senza costi in più. Alternative gratuite valutate: accesso dal telefono con Tailscale (gratis, Mac acceso) o un server gratuito tipo Oracle Cloud «Always Free» (regione europea; da decidere).
14. **Il giro del motore ogni 10 minuti non serve**: basta 1-2 al giorno, più l'aggiornamento a richiesta. → `GAS_CRM_SCAN_MINUTI` di default 720 (2 al giorno); resta il giro subito a ogni cambio e col pulsante «Scansiona». Il giro non usa token.

## 21 novembre 2026 — «pronto all'uso» e risposte alle domande 2 e 3

15. **«Online» voleva dire «pronto all'uso»**: il CRM si usa sul Mac, dal browser del Mac; non va pubblicato su internet. → nessuna modifica; per aprirlo dal telefono la strada gratuita e privata resta Tailscale, da decidere.
16. **WhatsApp Business: l'operatore non sa come avere l'accesso API.** *(Obiettivo superato dalla 29.)* → per ora i messaggi li scrive il CRM e li manda l'operatore a mano, dopo averli approvati (com'era già deciso). L'accesso API di Meta si prepara solo quando si vorrà l'invio automatico, con una guida passo passo.
17. **Bacheca comune tra le chat: sì** («sarebbe veramente utile»). → `reports/bacheca.md`, con la regola in CLAUDE.md §3: ogni chat la legge all'avvio e ci scrive le notizie che toccano anche le altre.

## 23 novembre 2026 — usare il CRM parlando con Gas

18. **L'operatore vuole dare comandi al CRM tramite Gas** (Telegram e voce): aggiungere, togliere, farsi ricordare le cose. Ha scelto la proposta «Sì, fallo tu qui». → Gas può **leggere** il CRM quando serve; **scrive solo dopo il «sì» dell'operatore** (firma su Telegram, che mostra per esteso cosa cambierà). Gli **importi** li prende solo dai messaggi dell'operatore: se la cifra non c'è, Gas la chiede e non la inventa. **Niente cancellazioni**: «togliere» un cliente vuol dire archiviarlo (stato «perso»), i dati restano. I **promemoria** arrivano su Telegram all'ora scelta. I dati dei clienti, anche qui, li vede **solo Opus** (punto 10).
19. **«Sempre Opus»** (scelta dell'operatore fra tre opzioni, dopo la nota V-1 della verifica esterna della PR #397: un cliente nuovo scritto senza le parole del CRM arrivava prima a un modello minore). → tutto quello che l'operatore scrive o dice a Gas (Telegram, voce, terminale, e anche i compiti della notte e in sottofondo) lo legge solo Claude Opus. Interruttore `GAS_SOLO_OPUS`, acceso di default; con `GAS_SOLO_OPUS=0` nel `.env` si torna alla scelta per parole (filtro dei clienti). Limite (review #848-CRM): a voce l'audio passa comunque da Groq (trascrizione) e la risposta da ElevenLabs (voce), come prima. Contro accettati: se Opus non c'è (forte spento o tetto del giorno finito) Gas non risponde finché non torna; a voce può essere un po' più lento; il tetto giornaliero del forte si consuma prima.

## 24 novembre 2026 — CRM sempre acceso e revisione in più

20. **Gli script del CRM passano dal revisore** («ci sta comunque una revisione in più, dato che comunque sono dati personali dei clienti e non dobbiamo fare assolutamente neanche un errore»). → `scripts/crm/` entra nel perimetro di review (`.claude/perimetro_review.txt`), come `scripts/voce/`.

## 25 novembre 2026 — dashboard anche dal telefono

21. **La dashboard si deve vedere anche dal telefono** («sì fallo, voglio vederla anche dal telefono»; scelta dopo la proposta di una rete privata tra i dispositivi; era la domanda aperta del punto 15). → Tailscale con `tailscale serve`: il CRM resta su 127.0.0.1 e non si apre a internet; il telefono entra solo dalla rete privata dell'operatore, in HTTPS, col token. Il server accetta, oltre a `localhost` e agli IP, solo il nome `*.ts.net` del Mac dichiarato in `GAS_CRM_NOME_TAILSCALE`, e da lì il cookie è `Secure`. Mai il funnel (pubblico): `scripts/crm/telefono.sh` si ferma se lo trova. Sul Mac resta l'icona «CRM Gas» della Scrivania (fatta da `installa.sh`).
22. **Un dato del CRM anche senza campo, senza app nuove** («per forza tailscale? … posso accederci eventualmente offline … mi serve solo un dato al volo»; scelte: «Sì, fai la scheda» e «Scheda ora, modifiche col server»). → «Scheda clienti.pdf» protetta da password (AES-256) in iCloud Drive, da aprire con l'app File dell'iPhone anche offline; rifatta solo quando cambiano i dati (e ricontrollata una volta al giorno per il cambio del mese), zero token; password propria `GAS_CRM_SCHEDA_PASSWORD` di almeno 16 caratteri (dal 3 dicembre 12: decisione 23) e diversa da quella delle copie cifrate (R-864-1). Le modifiche fatte senza connessione (che l'operatore vuole salvate «al 100% senza errori» quando torna la linea) si costruiscono col server di Gas, sempre acceso: coda sul telefono, invio con identificativo unico (mai due volte), rifiuti mostrati e mai persi. Tailscale resta per la dashboard dal vivo finché il CRM non va sul server.

## 3 dicembre 2026 — password più corte

23. **Token della dashboard e password della scheda: almeno 12 caratteri** («metti tutti e due a 12», dopo il consiglio contrario dell'agente per la scheda). → `TOKEN_MIN` (server) e `PASSWORD_MIN` (scheda) da 16 a 12; la password della scheda resta DIVERSA da quella delle copie cifrate. Rischio accettato dall'operatore: il PDF sta in iCloud e chi lo prende può provare password senza limiti, quindi una password corta si indovina più in fretta; consiglio scritto: una frase non banale, niente nomi o date. La dashboard resta protetta dal blocco dopo 10 tentativi e dalla rete privata.

## 6 dicembre 2026 — broker dei clienti e accordi coi broker

24. **Deal per broker** («mettiamo i miei attuali deal tra rebate personale, performance fee e cpa ordinate tutti in base al broker su cui sta il cliente … se devo ad esempio fare una cpa e devo cambiare broker, so già su che broker è il cliente attualmente»). → Da costruire (fetta 2 di `guida.md` §7): per ogni broker gli accordi dell'operatore (rebate personale, performance fee, CPA) e, per ogni cliente, il broker su cui sta adesso, con le viste ordinate per broker. Le cifre dei deal si inseriscono nel CRM sul Mac e non vanno mai nel repo, che è pubblico.
25. **Servizi e commissioni inseriti direttamente nel CRM** (risposta alla domanda 1: «ok ora inserisco», dopo la proposta dell'agente di non scrivere le cifre in chat). → L'operatore compila la scheda «Servizi» della dashboard: modo di pagamento (percentuale sul profitto, percentuale annua sul capitale, fisso mensile), cifra e capitale minimo. Le cifre restano nel database del CRM sul Mac e non vanno mai nel repo, che è pubblico, né in chat.

## 10 dicembre 2026 — broker, cifre dei deal e momento dei messaggi

26. **Broker del cliente: attuale più storico** («attuale piu storico però sappi che abbiamo più deal con broker diversi»). → Per ogni cliente il broker su cui sta adesso e l'elenco dei broker su cui è già stato, con le date (serve per le CPA, che di solito valgono solo per clienti nuovi su quel broker). L'operatore ha deal con più broker, e con uno stesso broker possono esserci più accordi (rebate personale, performance fee, CPA): il modello dei dati deve permettere più deal per broker.
27. **Le cifre dei deal le dà l'operatore all'agente** («no io le do a te poi tu fai tutti i tuoi calcoli ecc», risposta alla proposta di inserirle da sé nella dashboard). → L'operatore scrive le cifre in chat; l'agente le inserisce nel CRM sul Mac e ci fa i calcoli (per esempio quale broker o quale deal conviene per un cliente). Vale per i deal; per i servizi resta la decisione 25 finché l'operatore non dice altro. Le cifre restano nella chat e nel database del CRM sul Mac, MAI nel repo, che è pubblico. Come inserirle sul Mac (cartella del Mac collegata alla sessione, oppure comandi da incollare) si decide quando la fetta dei deal è pronta. *Stato all'11 dicembre:* fetta pronta (scheda Broker, broker attuale e storico, «CPA che si possono fare», comando `deal-importa` da incollare); mancano le cifre.
28. **Quando scrivere ai clienti** (risposta alla domanda 2, parte «ogni quanto»: «dipende dal cliente e anche ogni quando facciamo profitto. solitamente il momento migliore è quando il cliente è caldo no? che è felice»). → Niente frequenza fissa uguale per tutti: la frequenza è per cliente, e il momento giusto per proporre qualcosa (presentazione, servizio nuovo, più capitale) è subito dopo un risultato positivo, quando il cliente è contento. Da costruire nel motore dei follow-up al posto del solo «una volta al mese». Restano aperte le altre parti della domanda 2: quanto deve rendere ogni cliente e cosa non proporre mai.

## 19 dicembre 2026 — messaggi WhatsApp in autonomia con la lista da approvare

29. **I messaggi WhatsApp li manda Gas o il CRM da soli, con al massimo un «sì» dell'operatore sulla lista** («i messaggi su whatsapp dovrà farli in autonomia gas o il crm al massimo una mia approvazione, preparandomi la lista le persone che vai a contattare. e ti dico si o no. ma tanto maggior parte delle volte ti dirò si»). → Il CRM prepara la lista (chi, quale proposta, perché adesso) e Gas la manda all'operatore; l'operatore risponde sì, no o «sì tranne…» per tutta la lista in una volta, non messaggio per messaggio; dopo il sì l'invio parte senza altri passaggi, sempre a scaglioni (decisione 4). Resta l'approvazione della decisione 7, ma sulla lista intera. Prende il posto della 16 come obiettivo: l'invio a mano resta solo finché non c'è un canale automatico permesso. Come farlo, e il blocco da verificare sulle regole di WhatsApp per chi fa trading: `proposta_whatsapp_upsell.md` (da rivedere insieme). Nella stessa richiesta: studiare un messaggio di upsell che faccia leva sulla psicologia, da rivedere insieme (stesso file, parte 2).

## 20 dicembre 2026 — risposte sulla proposta WhatsApp

30. **Quanti messaggi al giorno: «solo quelli che servono»** (risposta alla domanda sul ritmo degli scaglioni). → Nessun tetto fisso deciso dall'operatore: partono solo i messaggi dei clienti che il CRM sceglie (decisione 28, momento caldo) e che l'operatore approva (decisione 29). La pausa tra un messaggio e l'altro degli scaglioni (decisione 4) è una scelta tecnica dell'agente, per non far bloccare il numero.
31. **Politica di WhatsApp: «chiedi l'accesso al sito»**. → Accesso dato (siti ufficiali di WhatsApp e Meta aperti alla sessione cloud della chat CRM, 20-12) e politica letta: il trading non è tra i settori vietati; vietati cripto e opzioni binarie; servono consenso dei clienti, modelli approvati da Meta e un costo per messaggio. Dettagli e zona grigia in `proposta_whatsapp_upsell.md`, sezione 2.
32. **Approvazione semplice, a bottoni** («qualcosa di semplice, niente di sofisticato. anche un semplice bottone con 'va bene' e uno con 'non va bene' o 'modifica'»). → Su Telegram la lista arriva con i bottoni «Va bene», «Non va bene» e «Modifica» sotto il messaggio, niente da scrivere. «Modifica» permette di togliere qualcuno o cambiare un testo prima dell'invio. I bottoni stanno nel bot Telegram (zona Motore): la parte del bot si concorda con M1.
33. **Nomi dei clienti nella lista su Telegram: sì** («si, che problemi potrei creare?»). → Nella lista solo nome e proposta: niente telefono, niente cifre. Rischi spiegati all'operatore il 20-12: Telegram è un servizio esterno e le chat coi bot non sono cifrate da un capo all'altro; chi entra nel suo Telegram (telefono perso, account rubato) vede i nomi. Consigliata la verifica in due passaggi su Telegram.
34. **Invio automatico con l'API di Meta: «facciamolo pure adesso»**. → Si prepara ora: guida passo passo per l'operatore (account Meta, numero, modelli dei messaggi, token) e, nella chat CRM, il modulo del CRM che spedisce i messaggi approvati. Il token di Meta resta solo sul Mac, mai in chat né nel repo.

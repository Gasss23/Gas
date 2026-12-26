# Guida — invio automatico dei messaggi WhatsApp con l'API di Meta (decisione 34)

> **Una delle due strade per l'invio tutto automatico** (23-12, decisione 38): questa (a pagamento per messaggio, numero nuovo; anche qui Meta può limitare o bloccare il numero se la qualità cala o le regole non sono rispettate, ma il rischio riguarda il numero nuovo, non quello di sempre, ed è molto più basso rispettando le regole di Meta) oppure Gas che comanda l'app di WhatsApp sul Mac (gratis, ma contro i termini di WhatsApp). Sceglie l'operatore. **Riservatezza**: con l'API i messaggi passano dai server di Meta, che riceve nome, telefono e cifre dei clienti; le chat dell'app di oggi sono cifrate da un capo all'altro.
>
> 20 dicembre 2026, chat CRM. Fatti presi dalle pagine ufficiali di Meta (developers.facebook.com, whatsappbusiness.com) lette il 20-12; i link sono in fondo. Nessun segreto in questo file: il token di Meta va solo nel `.env` del Mac.

## Passo 0 — Quale numero usare (decide l'operatore)

| Scelta | Come funziona | Pro | Contro |
|---|---|---|---|
| **A. Numero nuovo, solo per i messaggi automatici** (consigliata) | Una SIM nuova o un numero che riceve SMS o chiamate, **mai usato su WhatsApp**. Il WhatsApp Business di oggi resta com'è. | Semplice, nessun intermediario, nessun rischio per il numero di oggi. | I clienti vedono un numero nuovo. Le loro risposte arrivano al numero nuovo: nel messaggio si mette un bottone «Scrivimi» che apre la chat col numero di sempre. |
| B. Stesso numero di oggi, insieme all'app | Meta lo permette («coexistence») **solo passando da un partner di Meta** (azienda intermediaria). | I clienti vedono il numero di sempre; chat sincronizzate. | Serve un intermediario che costa e vede i dati dei clienti (contro la regola della massima riservatezza, decisione 9); si perdono liste broadcast, posizione dal vivo, messaggi effimeri; i dispositivi collegati vengono scollegati. |
| C. Spostare il numero di oggi sull'API | Il numero va cancellato da WhatsApp prima di registrarlo. | — | Si perde l'app su quel numero. Sconsigliata. |

## Passi dell'operatore (con la scelta A)

1. **Portfolio aziendale**: su business.facebook.com crea il portfolio dell'attività (nome dell'attività, il tuo nome, email di lavoro).
2. **App**: su developers.facebook.com/apps → «Crea app» → caso d'uso «Connect with customers through WhatsApp» → scegli il portfolio del passo 1 → «Start using the API». Meta crea da sola un numero di prova.
3. **Numero vero**: nella sezione dell'API → aggiungi numero → nome visualizzato (il nome dell'attività: Meta lo controlla) → codice via SMS o chiamata → **PIN di 6 cifre** (salvalo nel gestore delle password).
4. **Pagamento**: aggiungi una carta nel Billing Hub del portfolio. Senza metodo di pagamento i messaggi non partono.
5. **Token permanente**: Impostazioni del business → Utenti di sistema → Aggiungi (ruolo admin) → Assegna risorse: l'app (gestione completa) e l'account WhatsApp → Genera token coi permessi `whatsapp_business_messaging`, `whatsapp_business_management`, `business_management`; scadenza: la più lunga proposta. **Non incollarlo in chat**: lo metti nel `.env` del Mac col comando che ti prepara la chat CRM (lo legge senza mostrarlo).
6. **Due numeri da passare alla chat CRM** (non sono segreti): l'ID del numero di telefono («Phone number ID») e l'ID dell'account WhatsApp («WhatsApp Business Account ID»), dalla pagina dell'API.

## Passi della chat CRM

7. **Modelli dei messaggi**: i testi approvati (proposta, sezione 3) diventano modelli di Meta, in italiano, categoria «marketing», con le variabili `{{1}}`, `{{2}}`… al posto di nome, servizio, risultato, e un bottone «Scrivimi» verso il numero di sempre. Si inviano a Meta con l'API; l'esito arriva entro 24 ore. Regole di Meta: una variabile non può stare all'inizio o alla fine del testo, niente simboli come # $ % nelle variabili.
8. **Consenso dei clienti**: Meta vuole che il cliente abbia dato il numero e il consenso a ricevere messaggi da noi, col nome dell'attività detto chiaramente. Proposta: dal WhatsApp di sempre si manda una volta «Ti scriverò anche dal numero … per aggiornamenti e proposte. Va bene?»; chi risponde sì viene segnato nel CRM. Senza consenso segnato, il CRM non spedisce.
9. **Invio dal CRM**: dopo i bottoni su Telegram (decisione 32), il CRM spedisce i messaggi approvati a scaglioni (decisioni 4 e 30), con la chiamata ufficiale di Meta (`POST https://graph.facebook.com/<versione>/<ID del numero>/messages`). Il token resta nel `.env` del Mac.
10. **Risposte e STOP — serve PRIMA del primo invio vero.** Il numero nuovo non ha l'app: se un cliente risponde lì (anche STOP), senza webhook nessuno lo legge, e la politica di WhatsApp chiede di togliere subito chi chiede di smettere. Quindi prima del primo invio vero il CRM deve ricevere le risposte dall'API (webhook): serve un indirizzo internet pubblico del Mac; proposta da verificare: Tailscale Funnel (già usato per la dashboard dal telefono, decisione 21). Il CRM segna da solo gli STOP e inoltra le altre risposte all'operatore su Telegram. Il bottone «Scrivimi» verso il numero di sempre resta, per chi vuole parlare con l'operatore. In più WhatsApp permette al cliente di bloccare da sé i messaggi promozionali.

## Limiti e costi

- **Limite**: senza verifica dell'attività, al massimo **250 clienti diversi** in 24 ore fuori dalle conversazioni aperte da loro. Basta per partire; si alza verificando l'attività.
- **Costo**: si paga ogni messaggio consegnato; l'Italia ha una tariffa sua per i messaggi marketing, da leggere sul listino di Meta (la cifra non era nelle pagine lette). Per le risposte entro 24 ore da un messaggio del cliente la pagina dei prezzi per sviluppatori (letta il 20-12) dice: «a free tier of 1,000 service messages per month» per ogni numero, dal 1° ottobre 2026; la pagina commerciale di WhatsApp dice invece che i messaggi di servizio non si pagano. Le due pagine non coincidono: da ricontrollare sul listino prima di partire.
- **Modelli**: fino a 250 per account senza verifica.

## Fonti ufficiali (lette il 20-12)

- Avvio dell'API: https://developers.facebook.com/docs/whatsapp/cloud-api/get-started
- Numeri di telefono: https://developers.facebook.com/documentation/business-messaging/whatsapp/business-phone-numbers/phone-numbers
- Stesso numero con l'app (solo partner): https://developers.facebook.com/documentation/business-messaging/whatsapp/embedded-signup/onboarding-business-app-users
- Token: https://developers.facebook.com/documentation/business-messaging/whatsapp/access-tokens
- Modelli e revisione: https://developers.facebook.com/documentation/business-messaging/whatsapp/templates/overview , https://developers.facebook.com/documentation/business-messaging/whatsapp/templates/template-review
- Limiti: https://developers.facebook.com/documentation/business-messaging/whatsapp/messaging-limits
- Invio: https://developers.facebook.com/docs/whatsapp/cloud-api/guides/send-messages
- Prezzi: https://developers.facebook.com/docs/whatsapp/pricing
- Consenso: https://developers.facebook.com/docs/whatsapp/overview/getting-opt-in
- Webhook: https://developers.facebook.com/docs/whatsapp/cloud-api/guides/set-up-webhooks

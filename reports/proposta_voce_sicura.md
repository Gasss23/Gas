# Proposta — Server voce reso sicuro (R8, chat M2, 9 novembre 2026)

Solo documento. Ordine dell'operatore via M1 (9 nov notte): «prima una proposta breve con opzioni e raccomandazione, poi il codice; la PR resta aperta per l'operatore».

## Oggi
- Il server voce (`python -m modules.voice.server`) ascolta su **127.0.0.1:8765** (si apre all'esterno solo con `GAS_VOICE_BIND`), **HTTP in chiaro**.
- Un **token fisso** (`GAS_VOICE_TOKEN`, obbligatorio, confronto a tempo costante). Non scade mai: chi lo copia lo usa per sempre.
- **Tetto orario** solo sulle richieste parlate e su quelle a testo con voce (`GAS_VOICE_MAX_TURNI_ORA`, default 60). Nessun limite sui tentativi con token sbagliato né sulle richieste a testo senza voce.
- Client: la pagina nel browser (`clients/voice/browser_server.py`, M2) e l'ascolto H24 del Mac (`clients/voice/ascolto.py`, Mani), entrambi in locale.

## Rischi se il server esce dal Mac (VPS, telefono fuori casa)
1. In chiaro: token, audio e risposte (dati dell'operatore) leggibili da chi sta in mezzo.
2. Token eterno: una copia rubata vale per sempre.
3. Indovinare il token o consumare la quota (Groq, ElevenLabs, cervello forte) con richieste a raffica.

## Opzioni

**Connessione cifrata**
- **A1 — TLS nel server Python** (`ssl.SSLContext` su `HTTPServer`, certificato e chiave da file in `.env`). Pro: niente pezzi esterni. Contro: certificati da creare e rinnovare a mano; certificato autofirmato → avvisi sul telefono.
- **A2 — Tunnel privato (Tailscale o WireGuard), server sempre su 127.0.0.1/rete del tunnel**. Pro: cifratura e accesso solo dai dispositivi dell'operatore, zero porte aperte su Internet, niente certificati da gestire. Contro: un'app da installare sul Mac/VPS e sul telefono (configurazione dell'operatore).
- **A3 — Reverse proxy con HTTPS (Caddy/nginx + Let's Encrypt)** sul VPS. Pro: standard, certificato automatico. Contro: serve un dominio e una porta pubblica (superficie d'attacco esposta).

**Token che scadono**
- **B1 — Token di sessione a scadenza**: il token lungo (`GAS_VOICE_TOKEN`) serve solo a `POST /voce/sessione`, che restituisce un token breve (es. 12 ore, casuale, solo in memoria del server). Le richieste normali usano il token breve. Revoca: riavvio del server o `POST /voce/sessione/chiudi`.
- **B2 — Token firmato (HMAC) con scadenza dentro** (`scadenza.firma`). Pro: niente stato nel server. Contro: revoca solo cambiando il segreto.

**Limite di richieste**
- **C1 — Tetto ai tentativi falliti per IP** (es. 10 in 10 minuti → 429 per 15 minuti, nel log solo IP ed esito).
- **C2 — Tetto anche alle richieste a testo** (oltre a quello parlato già presente).

## Raccomandazione
1. **A2 (tunnel privato)** per uscire dal Mac: la cosa più sicura e meno da mantenere; il server resta su 127.0.0.1 o sull'indirizzo del tunnel, mai esposto su Internet. **A1 come opzione nel codice** (attiva solo con `GAS_VOICE_TLS_CERT`/`GAS_VOICE_TLS_KEY`), per quando serve senza tunnel.
2. **B1 (token di sessione a scadenza)**, con il token lungo che resta valido come oggi finché i client non sono aggiornati (`GAS_VOICE_SOLO_SESSIONE=1` per spegnerlo dopo). Così la pagina e l'ascolto H24 non si rompono il giorno del merge.
3. **C1 + C2**: tetto ai tentativi falliti per IP e alle richieste a testo.
4. Avvio rifiutato se `GAS_VOICE_BIND` non è locale e non c'è né TLS né tunnel dichiarato (`GAS_VOICE_RETE_PRIVATA=1`): fail-closed.

## Fette proposte (codice solo nel server voce di M2; client dell'ascolto: Mani)
1. C1 + C2 + avvio rifiutato fuori da 127.0.0.1 senza TLS né rete privata.
2. A1 (TLS opzionale) con test su un certificato generato nel test.
3. B1 (token di sessione) lato server, compatibile; poi i client (pagina: M2; ascolto H24: Mani).

## Stato
- **Fetta 1 FATTA in questa PR** (resta aperta per l'operatore): tetto ai tentativi con token sbagliato per IP (`GAS_VOICE_MAX_FALLITI`, default 10 in 10 minuti → 429 per 15 minuti a quell'IP, anche col token giusto); tetto alle richieste a testo (`GAS_VOICE_MAX_TESTO_ORA`, default 120/ora); avvio rifiutato se `GAS_VOICE_BIND` non è locale senza `GAS_VOICE_RETE_PRIVATA=1`. Su 127.0.0.1 (uso di oggi) nulla cambia per la pagina e l'ascolto H24, salvo i due tetti.
- Fetta 2 (TLS): dopo il sì dell'operatore su questa proposta (con la scelta del tunnel).
- **Fetta 3 (B1, token di sessione) — parte server FATTA il 17-12** (ramo `claude/voce-token-sessione`). **Deciso da M1 su delega dell'operatore il 17-12, durata 12 ore: l'operatore può cambiarlo.** `POST /voce/sessione` col token lungo dà un token di sessione casuale (`GAS_VOICE_SESSIONE_ORE`, default 12, al massimo 168), solo in memoria del server (un riavvio li revoca); vale come Bearer per ogni richiesta, ma non apre altre sessioni; `POST /voce/sessione/chiudi` ne chiude una (col token lungo: tutte). Al massimo 32 sessioni ricordate; una sessione scaduta si ricorda ancora per un giorno, così il client riceve «sessione scaduta» e i suoi tentativi non bloccano l'IP (R-998-1: sul Mac tutti i client arrivano da 127.0.0.1). Riserve basse della #496 chiuse il 18-12 (ramo `claude/voce-sessione-basse`): la scadenza segue l'orologio (`time.time`), non il monotonic che su macOS si ferma col Mac che dorme; una sessione chiusa (una o tutte) resta ricordata come scaduta; con 32 sessioni vive la nuova riceve 429 invece di far uscire una viva; al più 20 sessioni nuove all'ora (429 che non conta per il blocco; «chiudi tutte» col token lungo azzera il tetto). Una sessione chiusa resta revocata anche se l'orologio del computer va indietro (R-1005S-1). Limite (R-999S-2, ridotto): dopo un riavvio del server, oltre il giorno di ricordo, o quando una sessione ricordata esce dalla memoria piena (32 voci: esce per prima quella che si dimenticherebbe prima, bot #498 V-1/V-2) i token vecchi tornano a contare per il blocco: i client devono riaprire la sessione al primo 401. Limite dichiarato (secondo passaggio di M1): il token di sessione vale su OGNI endpoint, anche su quelli che cambiano qualcosa (`/voci/aggiungi`, `/voci/prova`), come il token lungo. Il token lungo resta valido come oggi: con `GAS_VOICE_SOLO_SESSIONE=1` vale solo per aprire e chiudere sessioni (risposta 401 che non conta per il blocco). Client (pagina e ascolto H24) NON toccati: si aggiornano in una fetta dopo, poi si accende `GAS_VOICE_SOLO_SESSIONE=1`.
- **Piano di passaggio alle sessioni (rollout)**: (1) oggi `GAS_VOICE_SOLO_SESSIONE` è spento, quindi il token lungo resta valido ovunque e la fetta 3 NON riduce ancora l'esposizione del token lungo; (2) la fetta dei client (pagina e ascolto H24, decide M1 chi la fa) li fa aprire una sessione all'avvio, RIUSARLA (mai una sessione nuova a ogni richiesta o caricamento della pagina: il tetto di 20 aperture all'ora è unico per tutti i client, R-1005S-3) e riaprirla solo al primo 401; (3) sul Mac si prova la voce con i client nuovi; (4) solo allora si accende `GAS_VOICE_SOLO_SESSIONE=1` nel `.env` e si riavvia il server voce: da lì il token lungo serve solo ad aprire e chiudere sessioni.
- **Fetta 4 (client) — FATTA il 18-12** (ramo `claude/voce-client-sessione`, permesso di M1 su `clients/voice/` e `scripts/voce/`): modulo comune `clients/voice/sessione_voce.py` (`SessioneVoce`). L'ascolto del Mac (`clients/voice/ascolto.py`: richieste a `/voice` e conferma) e il proxy della pagina (`clients/voice/browser_server.py`: `/voice` e richieste brevi) aprono la sessione col token lungo, usano il token di sessione, lo rinnovano quando mancano meno di 10 minuti (o metà durata) e, su un 401 col token di sessione, la scartano, la riaprono e ripetono la richiesta UNA volta (il 401 arriva prima del turno: nessun lavoro doppio). Il token lungo va alle richieste normali solo se il server è vecchio (`/voce/sessione` → 404); con ogni altro errore di apertura la richiesta parte con Bearer vuoto (401 che non conta per il blocco dell'IP) e la riapertura si riprova dopo un minuto. Il proxy prende il token PRIMA di collegarsi al server voce (a un thread). `GAS_VOICE_SOLO_SESSIONE` resta spento: lo accende l'operatore dopo la prova sul Mac. Audio lungo dopo un riavvio del solo server voce (review #1008-S, R-1008S-1): il server dà 401 prima di leggere il corpo e chiude, il client vede una connessione chiusa invece del 401; con il token di sessione la sessione si scarta lo stesso (la richiesta NON si ripete: l'utente ripete la frase). Accensione: con un server vecchio il client resta sul token lungo fino al suo riavvio (R-1008S-3), quindi si aggiorna e riavvia PRIMA il server voce, POI l'ascolto e la pagina, e solo dopo si accende `GAS_VOICE_SOLO_SESSIONE=1`. Riserve basse della #499 chiuse il 18-12 (ramo `claude/voce-sessione-basse2`): il modo «server vecchio» dura 10 minuti e poi si riprova ad aprire, e un 401 al token lungo in quel modo riapre subito (secondo passaggio di M1; chiude in pratica R-1008S-3); dopo un'apertura fallita per la rete, il primo 401 col Bearer vuoto riapre subito invece di aspettare 60 s (bot #499 V-1); la ripetizione del proxy parte fuori dal try (bot #499 V-2). Limiti dichiarati nel modulo: reset dopo l'avvio del turno (R-1010S-1), tetto di 20 aperture all'ora condiviso (R-1011SM-1), lock durante l'apertura. Delta della review #1012-S: a memoria piena le vive restano in fondo anche con l'orologio indietro (R-1012S-1); con server vecchio e token lungo sbagliato un solo tentativo che conta per richiesta (R-1012S-2); test di un errore nella ripetizione del proxy (R-1012S-3); i client chiudono la loro sessione all'uscita (atexit, bot #499 V-2; non con SIGTERM non gestito o kill). La sonda `clients/voice/probe_client_4a.py` manda ancora il token lungo a /voice: con `GAS_VOICE_SOLO_SESSIONE=1` riceve 401 (strumento di prova, da non usare dopo l'accensione).
- Limiti noti della fetta 1 (review #720-M2): (a) sul Mac tutti i client arrivano da 127.0.0.1 (la pagina passa dal suo proxy): un client rimasto con un token vecchio blocca per 15 minuti anche la pagina e l'ascolto H24 — scelta prudente, da confermare (R-720-2-M2); col tunnel ogni dispositivo ha il suo IP. (b) Oltre 1024 IP ricordati, i nuovi non vengono più bloccati (memoria limitata; irrilevante su 127.0.0.1 o tunnel, da rivedere prima di un uso sul VPS, R-720-4-M2). (c) Una riga di log per ogni richiesta bloccata (R-720-5-M2).

## Decisioni per l'operatore
- Sì/no ad A2 (tunnel) come via principale fuori casa, e quale (Tailscale è il più semplice).
- Durata dei token di sessione (proposta: 12 ore).
- Soglie: 10 tentativi falliti in 10 minuti per IP; 120 richieste a testo all'ora.

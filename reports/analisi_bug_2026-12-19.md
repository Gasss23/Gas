# Analisi interna dei bug — 19 dicembre 2026 (chat CRM)

> Richiesta dell'operatore (19-12): «fai una analisi interna e cerca bug all'interno del codice e della struttura … analizza tutto».
> Metodo: sei revisori in parallelo, uno per zona, in sola lettura; ogni bug con una prova (script o test) dove possibile. I punti segnati «verificato» li ho ricontrollati io sul codice. Nessun bug già presente in «Riserve aperte» di `reports/stato_progetto.md`.
> Chi corregge: ogni zona la sua chat (`reports/lavoro_parallelo.md`); la chat CRM ha corretto solo il CRM. Le altre voci aspettano M1 o l'operatore, che le assegnano.
> Questo file è un elenco di lavoro: quando una voce è corretta, segnarla con PR e data.

## Corretti dalla chat CRM (PR #533, mergiata il 19-12, 443b7bb2)

- **C-1 MEDIA** `modules/crm/motore.py`: il messaggio al cliente poteva attribuire il profitto al servizio sbagliato («Con Copy A questo mese sei già a +1.500 €» quando li aveva fatti Copy B, anche in pausa). Ora accanto al nome di un servizio si cita solo il suo profitto; se è zero, testo neutro. Verificato.
- **C-2 BASSA** `modules/crm/__main__.py`: `posizione --capitale` con un importo sbagliato apriva la posizione senza soldi. Ora è tutto o niente.
- **C-3 BASSA** `modules/crm/server.py`: la copia giornaliera contava solo il tempo di veglia del Mac (orologio monotonic). Ora usa l'orologio vero.
- **C-4 BASSA** `modules/crm/store.py`: il database del CRM nasceva leggibile da tutti gli utenti del Mac (0644). Ora è 0600.
- **C-5 BASSA** `modules/crm/server.py`: un POST «chunked» lasciava il corpo da leggere come richiesta successiva. Ora risponde 411 e chiude la connessione.
- Non corretta, COSMETICA: l'import CSV numera le righe in due modi diversi negli errori (righe del file da 2, righe di dati da 1).
- Riserve del revisore su queste correzioni (review #1068-CRM e #1069-CRM, tutte BASSE): R-1068CRM-1 nei testi dove il numero non sta accanto al nome del servizio (cross_sell livelli 2-3, referral) va ancora il profitto del servizio migliore, che può superare il risultato netto del cliente (serve un numero per segnaposto in `modules/crm/messaggi.py`, fetta a parte); R-1069CRM-1 nessun test sulla guardia «niente numero senza profitto del mese» dell'aumento; R-1069CRM-2 con `GAS_CRM_SOGLIA_EURO=0` il motivo della scansione automatica dice «scelta dell'operatore» (preesistente).
- Bot sulla #533 su f60ba629: in più una BASSA sul test del 411 (manca il caso con Transfer-Encoding e Content-Length insieme; messaggio «serve Content-Length» fuorviante in quel caso).
- Verdetto finale del bot sulla #533 (APPROVATO CON RISERVE): in più una BASSA (il cross_sell livello 3, che non nomina servizi, ora è neutro quando il profitto viene da una posizione in pausa: stessa fetta di R-1068CRM-1) e una COSMETICA (due orologi nel guardiano).

## Zona Motore (gas.py, brains/, modules/gate, modules/telegram, modules/memory)

1. **ALTA, verificato** `modules/telegram/bot.py` `_send_text`: oltre 4096 caratteri il testo viene tagliato a 4090 + «\n…[troncato]» = 4102 caratteri. Telegram lo rifiuta (400) e la risposta NON arriva per niente; il log ha solo un warning. Basta una risposta lunga di Opus. Conta anche i caratteri Python e non le unità UTF-16 di Telegram, quindi con le emoji anche un testo più corto viene rifiutato (lo stesso vale per `messaggi_recap` di /clear). Fix: tagliare con `_tronca_utf16` e `lunghezza_telegram` (già nel file), meglio dividere in più messaggi.
2. **MEDIA, verificato** `modules/gate/gate.py` (`_LIVELLO3_PREFISSI`, `_DENY_WRITE_SUFFIXES`) e `gas.py` `_SAFE_PATH_DENY_PREFIXES`: `.gas_voce/verifica/<modello>_verifier.pkl` è scrivibile con write_file al livello 1 (firma solo se la finestra è contaminata). L'ascolto lo carica con pickle al riavvio, fuori dalla sandbox e dal cancello: esegue codice. La scrittura cancella anche il verificatore addestrato sulla voce dell'operatore (non è nello snapshot). Fix: `.gas_voce` al livello 3 e nelle liste di divieto, `.pkl`/`.pickle`/`.joblib` tra le estensioni vietate. Fetta di sicurezza: serve il secondo passaggio.
3. **MEDIA, verificato** `gas.py` `clear_history`: /clear cancella `.gas_history.json` senza il lucchetto della storia. Un altro kernel acceso sulla stessa cartella (server voce, bot) trova il file mancante e al suo salvataggio riscrive tutta la conversazione di prima del /clear, dati di clienti compresi. Fix: /clear scrive `[]` in modo atomico sotto il lucchetto, così l'unione tiene solo i turni nuovi.
4. **MEDIA, verificato** `brains/model_ids.py`: gli ID dei modelli (`GAS_MODEL_CLAUDE_FORTE`, `GAS_MODEL_CLAUDE_CLIENTI`, Gemini, prezzi Groq) si leggono all'import, ma il `.env` si carica dopo (`_carica_dotenv()` in `main()`). I servizi launchd prendono la configurazione solo dal `.env`: un valore messo lì viene ignorato in silenzio. Oggi i default sono giusti (Opus per i clienti); il problema esce solo se l'operatore cambia un modello nel `.env`. Fix: leggere gli ID al momento dell'uso, o caricare il `.env` prima dell'import.
5. BASSA `modules/telegram/bot.py`: /clear, /notte e /compito non controllano il mittente (`_comandi_dal_mittente`), a differenza di /coda, /ferma e /togli. Conta solo se una chat di gruppo è tra le chat ammesse: un altro membro potrebbe cancellare la storia o lanciare un giro di notte.
6. BASSA `gas.py` `_build_system_prompt`: `gas_identity.md` non UTF-8 o illeggibile fa crashare l'avvio del kernel invece del ripiego sul prompt base (CLAUDE.md §6). I servizi launchd ripartirebbero in loop.
7. BASSA `gas.py` `run_turn`: `_testo_operatore_turno` vale anche nei turni che non sono dell'operatore (inoltri, altri membri), quindi il controllo degli importi del CRM può accettare un importo scritto da altri. Attenuato dalla firma.
8. BASSA `modules/gate/gate.py`: altri file di stato ignorati da git (`gas_debug.log`, i file del bot Telegram, `.gas_voce/modelli/*.onnx`) sono scrivibili al livello 1 a finestra pulita; non sono nello snapshot.
9. BASSA `modules/memory/vectors.py` `ricostruisci_da_diario`: un errore passeggero del DB («database is locked») a metà ricostruzione sembra la fine del diario e svuota i vettori oltre quel punto.
10. BASSA `modules/memory/store.py` `_transiziona_lezione`: SELECT e poi UPDATE senza condizione sullo stato: due decisioni quasi contemporanee sulla stessa lezione (bot e voce) possono sovrascriversi.
11. BASSA `modules/sviluppo/firma.py`: il nonce si segna come visto prima di controllare la firma, quindi una copia del nonce in un commento più vecchio fa scartare il comando vero (lato sicuro: blocca, non lascia passare).

## Zona Voce (modules/voice, clients/voice)

1. **MEDIA, probabile (serve un microfono vero)** `clients/voice/ascolto.py`: se il microfono predefinito sparisce (AirPods, USB), la riprova ogni 5 s riapre sempre il dispositivo di quando è partito (PortAudio legge l'elenco una volta sola). L'ascolto resta vivo ma sordo, e launchd non lo riavvia. Fix: dopo N errori di fila, o senza audio per X secondi, uscire con errore così launchd lo riavvia.
2. **MEDIA/BASSA, provato** `modules/voice/server.py` `AnticipoVoce.testo`: se il primo paragrafo non finisce con . ! ? …, la prima frase si sente due volte («Ecco i lead di oggi:» e poi «Ecco i lead di oggi: Mario Rossi…»). Con la pagina del browser l'anticipo già pagato viene buttato.
3. BASSA, provato `modules/voice/server.py`: «mergia N» o «annulla richiesta N» mandati a testo con risposta audio fanno una sintesi ElevenLabs a ogni richiesta senza entrare nei tetti orari.
4. BASSA `clients/voice/ascolto.py`: se `stream.start()` fallisce dopo l'apertura, il flusso del microfono non si chiude (fino a 720 flussi persi all'ora con un errore persistente).

## Macchina di controllo e struttura (assegnata dall'operatore)

1. **MEDIA, verificato** `.claude/hooks/scrivi_rep.sh`: `git commit` senza percorso committa e pusha tutto quello che è in stage, non solo `reports/ultima_risposta.md`. Un file del motore in stage in attesa del revisore finirebbe committato senza review, sotto un messaggio «chore». Il trigger prende l'ultimo messaggio con «scrivi rep» in tutta la storia, quindi dopo un solo trigger ogni fine turno può ricommittare. Fix: `git commit -o reports/ultima_risposta.md` e trigger solo sull'ultimo messaggio dell'utente.
2. **MEDIA, verificato** `.claude/agents/memoria_revisore.md`: 1,9 MB (2651 righe), troppo per essere letta, mentre `revisore.md` dice che senza quella lettura la review non è valida: le lezioni più nuove, in coda, sono proprio quelle che non si leggono. La memoria è anche fuori dal perimetro di review e da `MACCHINA_BOT`, eppure il revisore la applica come istruzioni. Fix: un file corto di «lezioni attive» più un archivio, il file corto dentro la macchina del bot.
3. BASSA `.claude/hooks/review_gate.sh`: un `git … \` con `commit` a capo passa il gate (il controllo è riga per riga).
4. BASSA `.claude/settings.json`: i comandi degli hook usano `$CLAUDE_PROJECT_DIR` senza virgolette; con uno spazio nel percorso o un file mancante il gate non blocca (fail-open). Oggi il percorso del Mac non ha spazi.
5. BASSA `scripts/gasmerge.sh`: il commento dice che controlla la presenza di `unit-suite`, il codice controlla solo che ci sia almeno un check (il ruleset di GitHub blocca comunque).
6. BASSA `.github/workflows/verifica-bot.yml`: nessun controllo sui collegamenti simbolici della PR materializzata in `./pr` prima della lettura del bot.
7. BASSA `scripts/notte/`: unico servizio launchd fuori da `.claude/perimetro_review.txt`.
8. COSMETICHE: `git add .gas_history.json` in `fine-task.md` non fa nulla (file in `.gitignore`); il messaggio di stato dell'hook SessionEnd dice ancora «Auto-commit».
9. **Per l'operatore**: `reports/funnel/piano_editoriale_luca.md` e `.pdf` mettono nel repo PUBBLICO nome, cognome e profilo Instagram di un collaboratore, con la sua strategia. Da confermare se è voluto. **Aggiornamento 19-12 sera** (operatore: «togliamo il tag»): cognome, profilo Instagram e profilo della community tolti dai due `.md`, dal `.pdf` (rifatto) e da `stato_storico.md`. Restano nella storia di git: solo un repo privato o una riscrittura della storia li toglie del tutto (decisione dell'operatore).

## Aree controllate senza problemi (in breve)

Tetto di 10 iterazioni, cascata dei provider con log, solo Opus, `_get_window`; controlli SSRF del web; firma Ed25519, esecutore, cassetta; backup cifrato; sottofondo (firme HMAC, lucchetti, orari, ora legale); giro di notte; lucchetto e SIGTERM del bot; autenticazione e token della voce; tetto giornaliero della voce; server del CRM (loopback, token a tempo costante, CSRF, Host); `bot_esito.py` (nessuna MEDIA o ALTA passa come success); workflow senza injection; nessun segreto, DB o log nel repo; la CI esegue tutti i test unitari.

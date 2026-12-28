# Ultimo report — 2026-12-26 — comandi sul Mac, fetta 2b: rete filtrata per elenco (PR #560)

## DECISIONI UMANE RICHIESTE

1. Merge della PR #560. La #544, su cui è costruita, è su main dal 26-12 (f02bf36f). Fetta di sicurezza che tocca `scripts/`: `verifica-bot` sarà neutral, quindi decide l'operatore (CLAUDE.md §10), dopo il secondo passaggio di M1.
2. Conferma dell'elenco dei siti che Gas può raggiungere dalla gabbia (`reports/proposta_comandi_mac.md` §8, «elenco proposto dalla fetta 2b»).
3. Sul Mac: `scripts/gabbia/installa.sh` va lanciato solo dopo il merge di questa PR, così la password dell'amministratore serve una volta sola. Lo esegue M1.

## Esito

- **Rete filtrata per elenco** (decisione 3 dell'operatore, V-1 del bot sulla #534): `FATTA`.
  - Il proxy che c'era ha una modalità «solo elenco» con tetti suoi. Lascia passare solo nomi esatti, solo in https; un sito fuori elenco è rifiutato prima del DNS.
  - In più controlla il nome chiesto dentro il tunnel (SNI). Senza questo controllo un sito dell'elenco ospitato su una rete condivisa aprirebbe la strada a qualunque altro sito dello stesso fornitore.
  - Il profilo Seatbelt apre solo la porta del proxy, 47821 su questo computer.
  - Prova vera nel cloud: `curl`, `pip download` e `git clone` passano; `example.com` riceve 403; il tunnel con un nome diverso viene chiuso.
- **S-2** (secondo passaggio di M1 sulla #544): `FATTA`. La regola sudo permette solo il lanciatore di root, che scrive lui profilo, parametri, ambiente e cartella di partenza.
- **Secondo passaggio di M1 del 26-12 sulla #544** (https://github.com/Gasss23/Gas/pull/544#issuecomment-8082542379): `FATTA`. Le sue sigle S-1..S-6 sono diverse da quelle del 22-12, e la prima versione di questo report le aveva confuse (V-1 MEDIA della verifica esterna, https://github.com/Gasss23/Gas/pull/560#issuecomment-8083354896).
  - S-1: niente più `*` nella regola sudo (lanciatore di root).
  - S-2: comandi dalla cartella della copia, in una sessione nuova; `/dev/tty` vietato e provato.
  - S-3: `_gasprove` fuori da `admin`, `staff` e `wheel`; nome dell'utente separato solo con «_» davanti.
  - S-4: vietati `/Library/Application Support` e le cartelle `etc` e `var` di Homebrew, tranne i certificati pubblici.
  - S-5: il doctor dà FAIL se la gabbia installata ha un difetto; «non provata» (porta occupata, comando senza risposta) resta un avviso.
  - S-6: prove su `/Volumes`, portachiavi, le altre cartelle vietate e il volume dati.
- **Turno della gabbia**: `FATTA`. La sonda prende la porta del proxy prima di tutto; se è occupata non lancia niente, nemmeno il kill.
- **Note basse sulla sonda** lasciate aperte dalla #544: `FATTE`.
  - Tempo massimo complessivo (80 s con la pulizia, sotto i 120 s di `stato_gas`), con un tempo massimo che vale anche per `sudo`.
  - Resti di una sonda interrotta tolti dalla successiva; mai le copie di lavoro.
  - Controlli positivi per `ln` e per il volume dati; cartella di partenza; gruppi vietati per `_gasprove`.
  - `/private/var/folders` vietata; riferimento accanto al codice, non nella cartella da cui si lancia il doctor.
- **LEGGIMI**: `FATTA`. C'è una prova del profilo senza password, da lanciare prima di installare.
- **Riallineamento a main** dopo #542, #555 e #544: `FATTA` in d2ec3d89. Conflitti solo nei report; codice uguale all'unione automatica.
- **Secondo riallineamento a main**, dopo la #556: `FATTA` in 5d5b1f8d. Conflitti solo nei report e nella memoria del revisore.
- **Terzo riallineamento a main**, dopo la #558 (solo documenti): `FATTA` in 2e4eb153. Il codice non cambia.
- **Bot su 9c6c9317**: neutral, APPROVATO CON RISERVE, nessuna ALTA o MEDIA. La bassa (la sonda non prova una delle cartelle vietate) è corretta nella #561.
- **Verdetti su caa6886e**: bot (neutral) e verifica esterna APPROVATO CON RISERVE, nessuna ALTA o MEDIA. Le note, basse e cosmetiche, sono corrette nella #561.
- **Fetta 3** (`claude -p` nella copia): `DEFERITA — nella PR #561, sopra questa`.

Review: 
- #1101-G: APPROVATO CON RISERVE, sei basse e una cosmetica. Prima del commit ne ho chiuse cinque; una (kill di un `sudo` appeso) è dichiarata nel codice; la cosmetica è chiusa in gran parte.
- #1102-G, sullo stesso commit dopo le correzioni: APPROVATO CON RISERVE. Una bassa e una cosmetica, chiuse in questo giro.
- #1104-G, sulle correzioni dei punti di M1: APPROVATO CON RISERVE. Una MEDIA (la sonda confondeva «non provata» e «bucata»), tre basse e una cosmetica, corrette prima del commit.
- #1105-G, dopo le correzioni: APPROVATO CON RISERVE. Una bassa e due cosmetiche, da chiudere nella fetta 3; nello stato.
- #1120-G, sul merge di main: APPROVATO CON RISERVE. Tre basse, solo su `reports/stato_progetto.md` (righe su PR già mergiate rientrate da un merge precedente, elenco delle mergiate incompleto, un requisito della fetta 3 non scritto), corrette nello stesso merge.
- #1127-G, sul merge della #556: APPROVATO CON RISERVE. Una bassa e due cosmetiche, solo su `reports/stato_progetto.md` (cose da fare sul Mac e PR aperte non elencate), corrette nello stesso merge.

Test:
- `tests/test_unit_gabbia.py`: 140 passed, 2 skipped (shellcheck assente; un test salta da root). Prima: 64 passed, 2 skipped.
- `tests/test_unit_web_proxy.py`: 107 passed. Prima: 72.
- Kernel: 1453 PASS, 0 FAIL (1445 prima del riallineamento; gli 8 in più arrivano dalla #542).
- gabbia + web_proxy da utente senza privilegi: 248 passed, 1 skipped.
- Dopo la #556: gabbia, proxy, lettura del web, voce, ascolto, manutenzione, handoff e dotenv 1726 passed, 3 skipped.
- gabbia + web_proxy + web_leggi + manutenzione + handoff_check + dotenv: `863 passed, 3 skipped`.

## Anomalie

- Una riga vecchia sulla #554 («aspetta il verdetto del bot») era rientrata in main con un merge precedente e il file ricostruito da main la portava avanti: l'ha trovata la review #1120-G, ora è tolta.
- Il comportamento su macOS non si può provare da qui: lo dirà la sonda del doctor dopo l'installazione.
- Da questa sessione non riesco a scrivere a M1: il sistema blocca i messaggi verso una sessione collegata al Mac. Gli aggiornamenti passano dall'operatore.

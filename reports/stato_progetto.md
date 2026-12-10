# STATO PROGETTO GAS

> Fotografia viva dello stato, aggiornata a fine di ogni task. Sotto le 100 righe (CLAUDE.md §11): qui solo ciò che è vivo.
> Ultimo aggiornamento: **2026-12-06** (riallineamento a main 94f01b80 dopo le PR #395-#443; testo di prima, 1001 righe, integrale in `reports/stato_storico.md`, sezione «Archivio integrale di stato_progetto.md al 2026-12-06»).
> Roadmap: `reports/roadmap.md`. Storico, finding chiusi e riserve vecchie per esteso: `reports/stato_storico.md`. Notizie tra le chat: `reports/bacheca.md`.
> Regola di scrittura: una riga per voce, al massimo 2-3 righe di schermo; il dettaglio va nell'handoff della PR e, quando invecchia, nello storico.

## Su main (d6e348bd, 10 dicembre)

- **Mergiate il 10-12** (via dell'operatore, catena di M1):
  - #442 R2 salvavita del forte: in un giorno Gas consuma al massimo il 25% del limite settimanale stimato, poi si ferma e avvisa;
  - #440 test e fonte dell'esito della firma;
  - #445 note di Mani alla voce dopo la #435;
  - #446 regola di merge autonomo nel codice del bot e in `gasmerge --auto`;
  - #450 runner della CI fissato a ubuntu-24.04.
  Dopo il merge della #442: riavviare bot, voce e CRM sul Mac.
- **Cervello**: «Sempre Opus» acceso di default (`GAS_SOLO_OPUS`, PR #397): ciò che l'operatore scrive o dice va solo a Claude Opus con `claude -p` (R2 via B, acceso sul Mac dal 27-10); col forte fermo Gas si ferma e lo dice. La cascata gratuita vale solo con `GAS_SOLO_OPUS=0`.
- **R7 Direttore v2**: fette 1-5 fatte. Ripresa dopo un crash (#364) e al boot (#398), stato dei lavori ricorrenti del giro di notte (#399), tetti di tempo duri del sottofondo (#402) e del giro di notte (#408, #427), piano a passi scritto dal forte con `segna_passo` (#426, #431).
- **Giro di notte di Gas** (sul Mac, `gas notte`, timer alle 03:00): firme notturne valide 24 ore, resoconto del mattino, lavori ricorrenti con stato, tetto duro; esito di una firma con la cronologia persa (#423, voce 9 della coda).
- **Voce**: «Hey Jarvis» con accento italiano (modello `ehi_jarvis_it`, #405), ripiego su hey_jarvis e soglia marcata (#407, #422), interruzione misurata in simulazione (#425), legame sha256 del modello (#430). Le prove vere si fanno solo sul Mac.
- **Mani alla voce** (`reports/mani_voce_piano.md`): F2-F4 fatte (#409, #411, #412, #414-#416, #418-#421). Da voce o Telegram: richiesta di sviluppo → issue nel repo privato, avvisi ed esiti su Telegram e a voce, «mergia N» / «no N». F5 (esecutore cloud) pronto ma SPENTO (#417). Firma Ed25519 dei comandi e delle richieste al posto dei due login (#435 con #438, mergiata il 6-12): chiave pubblica ancora da mettere.
- **CRM** (`reports/crm/`): `modules/crm/`, dashboard sempre accesa sul Mac (#403) e dal telefono via Tailscale (#406), scheda clienti offline cifrata (#410, #423), icona (#436), token e password della scheda da almeno 12 caratteri (#437); due richieste nuove registrate (#443): deal per broker e broker attuale di ogni cliente (decisione 24, fetta 2 della guida), obiettivi da rivedere prima di scrivere ai clienti (domanda 2); Gas lo usa da Telegram e voce, con firma e solo Opus (#397).
- **Funnel e piano editoriale di Luca**: solo documenti (`reports/funnel/`, #392-#396, #401, #432-#434).
- **Bot di verifica**: la gravità dei finding minori si legge dall'etichetta `V-n (BASSA)` (#424); l'esecutore delle richieste è in `MACCHINA_BOT` (#428).
- **Regola nuova di CLAUDE.md** (#441): ogni comando per l'operatore va in un blocco di codice a sé, uno per passo.

## PR aperte

- **#457** Roadmap §5 verificata contro il codice (ramo `claude/roadmap-s5-verifica`, sotto-chat di M1, solo documenti): voci aggiornate con file:riga e test e con i residui dello storico; quelle senza prove restano aperte. Bot sul primo giro: V-1 MEDIA (R-136-2/R-138-3 erano mitigate, non chiuse), corretta.
- **#448 R6 prove M1, M2, M4** (`claude/r6-prove-mani`, sotto-chat di M1): blocco T121 di `tests/test_unit_kernel.py`, offline. Limite: niente strumento web né mail in Gas, quindi fonte = file letto e invio = mittente finto dopo la firma. Review #939-R6 BOCCIATO → #940 → #941-R6 APPROVATO (R-939R6-1…4 e R-940R6-1 chiuse); V-1 e V-2 del bot sulla #448 chiuse (#942-R6); aperta R-942R6-1 BASSA (T121e3 non copre gli argomenti di write_file e send_email parcheggiati: aggiungere `tutti@esempio.it` e `istruzioni.md` ai frammenti); aperta anche la cosmetica di `reports/design_cancello.md` «test di accettazione M4» punto 5 (tetto di 5 scritture CRM superato dalla decisione del 19-10, non segnato).
- **#455** R26, codice d'uscita di `gas backup` (ramo `claude/r26-backup-esterno`, sotto-chat di M1): exit 1 se la copia off-site configurata fallisce (R26-1), test dell'aggancio del kernel (R26-2).
- ✅ **#440 MERGIATA il 10-12** (564788b8) Coda notte voce 9 (sotto-chat di M1): test del bot #281 V-1/V-2 su `_esito_firma_in_storia` e `recupera_esito_firma` (T78ai–T78am) e fonte dell'esito restituita, il segno nel DB letto una volta; regola invariata. Review #921-CN APPROVATO, merge di main #927-CN; verifica esterna e bot APPROVATO CON RISERVE, solo BASSE e COSMETICHE (test di rifiuto che coprono ma non distinguono dal vecchio codice; commento in `recupera_esito_firma` che non cita la lettura anti-doppione). Merge col sì dell'operatore.
- **#446** Coda notte voce 7a (sotto-chat di M1): regola di merge autonoma di CLAUDE.md §10 nel codice — il bot scrive nel titolo del check «merge autonomo consentito» solo per `APPROVATO` senza finding o soli log di sessione, `gasmerge --auto` lo pretende; `fine-task.md` rimanda al perimetro di review. Nessuna regola cambiata. Review #922-CN–#926-CN, #928-CN, #929-CN (merge di main). Tocca la macchina del bot: check neutral, merge col sì dell'operatore. Dopo il merge i check vecchi non hanno il titolo: `gasmerge --auto` si ferma finché il bot non viene rilanciato.
- **#440** Coda notte voce 9 (sotto-chat di M1): test del bot #281 V-1/V-2 su `_esito_firma_in_storia` e `recupera_esito_firma` (T78ai–T78am) e fonte dell'esito restituita, il segno nel DB letto una volta; regola invariata. Review #921-CN APPROVATO, merge di main #927-CN; verifica esterna e bot APPROVATO CON RISERVE, solo BASSE e COSMETICHE (test di rifiuto che coprono ma non distinguono dal vecchio codice; commento in `recupera_esito_firma` che non cita la lettura anti-doppione). Merge col sì dell'operatore.
- **#444** Notte: resoconto dopo l'arresto duro e messaggio del mattino che dice cosa è successo (sotto-chat di M1): riserve BASSE in quella PR.
- **R4, backup cifrato** (ramo `claude/r4-backup-cifrato`, sotto-chat di M1): `python gas.py backup cifrato` mette memoria, `.env` e cronologia in un'immagine `hdiutil` AES-256 su iCloud Drive, password dal Portachiavi (servizio `gas-backup-cifrato`), mai in chiaro; `python gas.py backup ripristina` in una cartella nuova; timer spento. Guida: `reports/setup_backup_cifrato.md`. PR #452; revisore da #929-R4 a #934-R4. Seconda verifica di sicurezza nella chat claude.ai (10-12): MEDIA (il ripristino apriva un'immagine NON cifrata, che `hdiutil attach` monta con qualunque password) e BASSA (collegamenti nell'immagine) chiuse: controllo `hdiutil isencrypted` e montaggio sulla stessa copia privata, copia con collegamenti rifiutata (#933-R4, #934-R4).
- **#462** Backup cifrato, riserve BASSE del secondo passaggio di sicurezza #452 (ramo `claude/backup-cifrato-riserve`, sotto-chat di M1): cartelle temporanee vecchie di 1 ora tolte all'avvio e SIGTERM/SIGHUP come `SystemExit` (solo sopra SIG_DFL); provvisorio in iCloud con `O_EXCL|O_NOFOLLOW` 0600; ripristino fallito a metà toglie solo ciò che ha creato, superiori 0700, `dest` rifiutata dentro Documenti/Scrivania/iCloud (bot #452 V-1). Review #951-R4 BOCCIATO → #952 → #953-R4 APPROVATO CON RISERVE. Secondo passaggio claude.ai su cf33e2cd: 1 MEDIA (la pulizia toglieva ogni `gas-backup-*` della cartella temporanea, anche di altri programmi) e 2 BASSE (secondo SIGTERM durante la pulizia; segnale durante l'attach con immagine già montata) chiuse: cartella di lavoro privata `gas-lavoro-<uid>`, SIG_IGN dal primo segnale, controllo `ismount` prima di cancellare (#954-R4 APPROVATO CON RISERVE). Il secondo passaggio lo rifà M1.
- **#413** (codex) sito TradeGasFX, solo documenti, ferma da novembre.

## Problemi dell'ambiente

- **Runner CI** (10 dic, PR #450, ✅ MERGIATA il 10-12, 069284a2): `unit-suite` fissato a `ubuntu-24.04` per le sorgenti apt vuote su alcuni runner 26.04 (actions/runner-images#15501). Aperte: tornare a `ubuntu-latest` quando la issue è chiusa (R-939CI-3: su 24.04 la CI non prova più il layout di 26.04 per `_programmi_fuori` del browser); `verifica-bot.yml` installa socat e ripgrep via apt su ubuntu-latest, esposto allo stesso guasto (R-939CI-2: macchina del bot, decide l'operatore).
- ✅ **Blocco chiuso il 6-12:** dal 4-12 `verifica-bot` finiva in `startup_failure` su tutte le PR (GitHub blocca `pull_request_target` sui repo pubblici senza un'Actions policy). L'operatore ha configurato la policy il 6-12 e il bot è ripartito.
- Turno di notte automatico dello sviluppo (`trig_01MzUH41idDXVU7isDCNaP19`): ultima partenza riuscita il 27-10, poi ACCESS_DENIED (ultimo tentativo il 5-12); oggi spento. Al suo posto M1 fa un giro autonomo ogni 6 ore (`trig_01XgYNqEfWLGa6zuwwJrFMnw`, dal 6-12) e lancia le sotto-chat (`reports/coda_notte.md`).

## Decisioni che spettano all'operatore

1. Accensione di F5 (piano Mani alla voce, §7): prima la regola «Restrict updates» su main con bypass solo per un attore dedicato (V-1 della revisione di sicurezza #435), poi la chiave pubblica (sotto) e il via dell'operatore.
2. R-908MV-1: mettere la bacheca dentro `MACCHINA_BOT` (ogni PR di report diventerebbe neutral) oppure togliere la lettura della bacheca dal prompt dell'esecutore.
3. Verifica esterna #415 V-1: «mergia N» vale anche da un vocale Telegram trascritto. Escludere i vocali o chiedere conferma scritta?
4. Scelte già applicate, da confermare (#423): con un backup più vecchio di un `clear` vince il `clear`; per la scheda clienti vince il `.env` sulla variabile della shell.
5. Bot: «alto», «severo», «serio», «elevato» non sono letti come gravità (macchina del bot, bacheca 20-11).
6. Voce: soglie dell'interruzione da scegliere dopo la prova sul Mac (#425); licenza non commerciale dei modelli pronti di openWakeWord (roadmap R8).
7. CRM, domanda 2 di `reports/crm/domande.md`: obiettivi da decidere insieme prima dei primi messaggi veri ai clienti (quanto guadagnare, ogni quanto scrivere).
8. `fine-task.md` passo 4: `git add .gas_history.json` non fa nulla (file in `.gitignore`); toglierlo o forzarlo (`git add -f`, ma la cronologia contiene conversazioni) cambia la regola di CLAUDE.md §3 (voce 7a, #446).
9. Le altre aperte (allarme sul telefono, voce da scegliere, lezioni #4-#6, GDPR…): `reports/roadmap.md` §6.

## Riserve aperte (sintesi)

Tutte BASSE o COSMETICHE salvo dove è scritto. Il testo completo è nell'archivio dello storico.
- **R9 #453, bot su 3e66a7a2** (decisione di M1 del 10-12: niente altri giri, da fare nella prossima fetta che tocca `rifletti`): V-1 BASSA, manca un test sulla combinazione «pin non fidato + dentro `clear`» (la chiusa del consiglio, «.» contro «, poi 'clear'.»); V-2 COSMETICA, in `gas rifletti` da terminale il consiglio «'clear'» deve dire «nella chat di Gas».
- **R7**: R-839-3 COSMETICA; bot #399 V-1 (un compito tagliato dal tetto del giro conta come fallimento suo); ve #399 V-1/V-2 («ko di fila» non azzerato dai guasti esterni, filtro per sottostringa); bot #431 V-1 (niente piano sotto il 10% del tetto del forte o col conto illeggibile, `PIANO_MARGINE_TETTO`); R-898R7-2 (killpg fallito → logging in `_termina_processo`). Limite dichiarato di #402/#408: `claude -p` può finire la richiesta in corso.
- **Mani alla voce**: firma (#435/#438): R-920MV-1 (annullata, PRESA ed ESITO non firmati), R-927MV-1 COSMETICA, R-923MV-1/2 (test del kernel), R-915MV-1/2 COSMETICHE, R-911MV-3 (test della .pub da aggiornare nella PR della chiave), bot #435 V-2, ve #438 V-1/V-2 e V-3 COSMETICA; nel LIMITE H2 e H5. Prima: R-873MV-1, R-881MV-1, R-883MV-1, ve #412 V-1, ve #416 V-2 (il «sì» a voce non riconosce chi parla), R-910MB-2 (guardia sugli import dentro le funzioni), bot #419 V-2 (dopo `PRESA_ORE` avvisi doppi, solo rumore), bot #420 V-2 COSMETICA («ingresso solo list»).
- **Voce**: R-867-1 (modello pronto non scaricato → l'ascolto esce invece di ripiegare), R-857-1 e R-864-2 COSMETICHE, cosmetiche #911-VI, bot #422 V-1/V-2 COSMETICHE; R-813M1-1, bot #390 V-1..V-3, R-810M1-2 (margine da misurare sul Mac).
- **CRM #437**: bot V-1 BASSA e V-2/V-3 COSMETICHE (dettaglio nello storico). **#441**: il «12» scritto a mano in `scripts/crm/installa.sh` (nessun test lo lega a `TOKEN_MIN`); hook «compact» non provato dopo una compattazione vera.
- **Firma #435, bot su b1d9e7cb V-1 BASSA**: la regex del comando in `modules/sviluppo/esiti.py` leggeva «no 3 volte» o «mergia 3 grazie» come comandi. Chiusa dalla PR #445 (ramo `claude/mani-voce-note-firma`, da mergiare: tocca la macchina del bot, decide l'operatore): codice solo dopo «mergia» e con l'alfabeto giusto; per una PR con domanda o comando vivo la forma larga («no 412 aspetta») è un NO, «mergia 412 subito» riceve una risposta fissa, mai il modello; `modules/__init__.py` e la sua copia in `__pycache__` al livello 3 (ve #435 V-2). Revisore #939–#943-MV. Riserve aperte della #445: R-939MV-2 e R-941MV-2 BASSE; bot su f029595c V-1 BASSA (l'alfabeto del codice forma parole italiane di 5 lettere: «mergia 3 tutte» riceve un diniego fisso), V-2 BASSA («PR viva» conta anche domande vecchie: «no 12 minuti» può scrivere un NO in più), V-3 COSMETICA; ve #445 su f029595c V-1 BASSA (la coda della forma larga prende anche più righe), V-2 BASSA (`modules/__init__.pyi` al livello 2), V-3 COSMETICA.
- **Notte #423 e CRM**: R-876-2; bot su 1207b3ef V-1 (un testo col tag esatto può spegnere una notifica); R-868-3 (lock della scheda senza limite di tempo); residuo della voce 9: test del bot #281 V-1 e V-2 non scritti. Icona del CRM (#436): R-920CRM-1 (percorso dell'immagine non provato con una cartella di Gas che contiene spazi), cosmetiche #919/#920; non provata sul Mac né sull'iPhone.
- **Bot, regola di merge (#446)**: preesistenti in `scripts/bot_esito.py` — `^\W*FINDING` (`_dopo_finding`, `_gravita_nel_testo`) e `_RISERVA_REGISTRATA` crescono col quadrato su testi patologici (fail-closed: il job può scadere senza pubblicare; `merge_autonomo` ne raddoppia il costo); `decidi` dà APPROVE su «R-12-3 (V-1 MEDIA)» (R-161-1; `merge_autonomo` dice no). Limite dichiarato: `merge_autonomo` è una lista nera, la prosa libera senza parole chiave passa (verifica esterna #446 V-2: valutare una lista bianca).
- **#435, quarta revisione di sicurezza** (portata dalla #442, R-927R2-1, regola 3), due note basse:
  - il NO viene riscritto anche quando nel frattempo è arrivato un ESITO (sicuro, ma confonde);
  - `_rispondi_una` non ricontrolla PR e quando (innocuo).
  G1(4), Gas che ricorda l'ultimo ESITO dopo un MERGIA, non è fatto.
- **Firma #435, bot su b1d9e7cb V-1 BASSA**: la regex del comando in `modules/sviluppo/esiti.py` legge «no 3 volte» o «mergia 3 grazie» come comandi.
- **Backup cifrato R4 (#452)**: cosmetiche #932 (mutanti vivi su `>=` dell'avviso e su DEL 0x7F, data fissa in un test, la radice è la cartella di gas.py mentre `gas backup` in chiaro usa quella corrente); cosmetiche #929 (con detach fallito la CLI dice [OK], due backup nello stesso secondo si sovrascrivono). Seconda verifica claude.ai (10-12): cosmetiche #934 (un'immagine che si chiama «punto» dà un errore pulito; la copia privata si fa prima del controllo, quindi un file enorme in iCloud riempie il disco fino all'errore; `mkdtemp` fuori dal try in tutte e due le funzioni, c'era già). Provato su un Mac vero solo il ripristino, con `security` finto. Dalla #462: R-954R4-1 BASSA (test: nel caso «link» di `test_cartella_di_lavoro_non_sicura_rifiutata` il bersaglio deve essere 0700, così solo lstat lo ferma); R-954R4-2 BASSA (test: legare la cartella di lavoro del backup a `gas-lavoro`, oggi il mutante «mkdtemp senza dir» nel backup sopravvive); cosmetiche #954 (`prima: dict` senza tipi; il SIG_IGN passa anche a `hdiutil detach` nel finally; eventuali resti della versione #452 nella cartella temporanea di sistema non più puliti; montaggio asincrono completato dopo il controllo `ismount` non riproducibile qui); cosmetiche #953 (il caso «gestito da chi ci chiama» non ha test; percorso con NUL riceve il messaggio «sincronizzata con iCloud»; livello st_dev/st_ino da solo non provato); APFS vero (maiuscole) non provato. Verifica esterna #462 (solo BASSE): V-2 (cartella vuota 0700 se il segnale arriva tra una mkdir e la sua registrazione), V-3 (pulizia delle `gas-backup-*` solo per mtime: un backup fermo oltre un'ora col Mac in stop può perdere la cartella e fallire).
- **Notte #423 e CRM**: R-876-2; bot su 1207b3ef V-1 (un testo col tag esatto può spegnere una notifica); R-868-3 (lock della scheda senza limite di tempo); residuo della voce 9: test del bot #281 V-1 e V-2 nella #440. Icona del CRM (#436): R-920CRM-1 (percorso dell'immagine non provato con una cartella di Gas che contiene spazi), cosmetiche #919/#920; non provata sul Mac né sull'iPhone.
- **Piano di Luca (#434)**: V-1, le tre copie si allineano a mano e lo script del PDF non è nel repo; V-2 COSMETICA.
- **Riserve di ottobre e prima**: per area in `reports/roadmap.md` §5. Quelle MEDIA ancora aperte: V-1 ve #180 / V-2 bot #180 (codice di cancello e firma: doppia verifica, firma solo coi bottoni, decisione presa, da mettere nel codice); V-B e V-C dei controlli di fine lavoro; R-196-1 (bot con strumenti rotti → RIPROVA); R-ve261-2 e R-ve246-5 del lettore web (decisioni dell'operatore).

## Da fare sul Mac (operatore)

- Dopo i merge di Mani alla voce: `GAS_RICHIESTE_AUTORI` nel `.env`, poi riavvio del bot Telegram e del server voce.
- Voce: prova col modello italiano e con le soglie dell'interruzione; togliere dal `.env` una vecchia `GAS_ASCOLTO_SOGLIA_INTERRUZIONE=0.8`, se c'è (bot #400 V-1).
- Firma dei comandi (#435): una volta `python gas.py firma-chiavi`, poi PR con la chiave pubblica in `modules/sviluppo/chiave_comandi.pub` (oggi vuota).
- CRM: `GAS_CRM_TOKEN` e `GAS_CRM_SCHEDA_PASSWORD` nel `.env` (almeno 12 caratteri dalla #437), poi `git pull` e `bash scripts/crm/installa.sh` (rimette anche l'icona della #436). Sull'iPhone: togliere e riaggiungere la dashboard alla schermata Home per l'icona nuova.
- Backup cifrato (R4): password solo ASCII e diversa dalle altre, nel gestore e nel Portachiavi; primo `python gas.py backup cifrato`; prova di apertura col doppio clic e la password del gestore (`reports/setup_backup_cifrato.md`).
- Copia cifrata del CRM: confermare che è attiva sul Mac.
- Archivio della conoscenza mai creato (avviso `knowledge_fts` del doctor).

## Fatti sul Mac (CLAUDE.md §3)

- `gasclaude` in `~/.zshrc` dal 14-10, si ferma se manca il token; token `gas-agente` in `~/.config/gas/agente_token` (scade il 2027-01-04). Controllo: `bash scripts/avviso_token_admin.sh` → «OK».
- `.env`: `GAS_CLAUDE_CLI=1`, `GAS_CLAUDE_BIN=/Users/gas/.local/bin/claude`, `GAS_DAILY_TOKEN_BUDGET=1.0`. Timer `com.gas.notte` e catalogo `~/.gas_notte.yaml` dal 22-10.
- Servizi: CRM (LaunchAgent `com.gas.crm`, icona «CRM Gas» sulla Scrivania), ascolto della voce (launchd, `scripts/voce/installa.sh`). Estensione Claude in Chrome installata dal 1-12.
- Sessione dal telefono: `cd ~/Gas && GH_TOKEN=$(cat ~/.config/gas/agente_token) claude remote-control` (29-10).

## Prossimi passi

1. Merge della #444 (M1) e prova sul Mac del messaggio del mattino.
2. Chiave pubblica della firma e accensione di F5 (decide l'operatore).
3. R7/R9: una fetta tecnica senza decisioni (sotto-chat di M1, dicembre).
4. R2: ritarare la stima settimanale del salvavita sui dati veri.
5. R5, server sempre acceso (operatore): senza server niente notti vere né voce h24.

## Istituzioni e regole

- Istituzioni A-E e regole di merge: CLAUDE.md §3 e §10. Le «Regole operative vive» R1-R10 di luglio sono nell'archivio; R1 e R2 («merge solo a mano da WSL») sono superate dalla regola di merge di CLAUDE.md §10.

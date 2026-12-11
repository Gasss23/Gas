# STATO PROGETTO GAS

> Fotografia viva dello stato, aggiornata a fine di ogni task. Sotto le 100 righe (CLAUDE.md §11): qui solo ciò che è vivo.
> Ultimo aggiornamento: **2026-12-11** (#470 riallineata a main 9fa54d9e con #465 e #467; #467 tra le mergiate); prima: **2026-12-10** (PR mergiate il 10-12 nell'elenco di «Su main», «PR aperte» allineata alle PR aperte su GitHub, PR #459 e #460 unite nella #460); prima: **2026-12-06** (riallineamento a main 94f01b80 dopo le PR #395-#443; testo di prima, 1001 righe, integrale in `reports/stato_storico.md`, sezione «Archivio integrale di stato_progetto.md al 2026-12-06»).
> Roadmap: `reports/roadmap.md`. Storico, finding chiusi e riserve vecchie per esteso: `reports/stato_storico.md`. Notizie tra le chat: `reports/bacheca.md`.
> Regola di scrittura: una riga per voce, al massimo 2-3 righe di schermo; il dettaglio va nell'handoff della PR e, quando invecchia, nello storico.

## Su main (9fa54d9e, 11 dicembre)

- **Mergiate il 10-12** (via dell'operatore, catena di M1):
  - #442 (8e617466) R2 salvavita del forte: in un giorno Gas consuma al massimo il 25% del limite settimanale stimato, poi si ferma e avvisa;
  - #440 (564788b8) test e fonte dell'esito della firma;
  - #445 (5b14b1d7) note di Mani alla voce dopo la #435;
  - #446 (d6e348bd) regola di merge autonomo nel codice del bot e in `gasmerge --auto`;
  - #450 (069284a2) runner della CI fissato a ubuntu-24.04;
  - #452 (959060e4) R4 backup cifrato;
  - #455 (48457a13) R26 codice d'uscita di `gas backup` (exit 1 se la copia off-site fallisce);
  - #448 (e69bc4b0) R6 prove M1, M2, M4 (blocco T121 dei test del kernel);
  - #457 (23d7b1e5) roadmap §5 verificata contro il codice (solo documenti; V-1 MEDIA del bot sul primo giro corretta);
  - #447 (355cd0dc) R6 C-pin: nel pin della memoria solo tipo ed esito delle righe del diario;
  - #456 (397b3e8f) test dei comandi dei vettori;
  - #453 (b522727c) R9 riserve piccole della riflessione;
  - #458 (5ff8b57e) R-412-1, parole vuote fuori dalla ricerca della memoria;
  - #454 (488899a0) R9: errori dei provider dal testo o dagli attributi difettosi non fermano più `rifletti` né il turno;
  - #444 (905b1a2f) notte: resoconto dopo l'arresto duro e messaggio del mattino a lista bianca;
  - #460 (28332bce) stato dopo la #452, «PR aperte» allineata a GitHub;
  - #462 (2b31f496) backup cifrato: riserve dei passaggi di sicurezza sulla #452 e sulla #462;
  - #461 (0dbb9bc1) R26: `gas backup` esce con 2 se la copia locale è fatta e l'off-site fallisce;
  - #463 (b7b7c169) R6: campi del kernel nel pin e argomenti dei lead nel diario solo come chiave;
  - #451 (927b3abc) R5: preparazione del server Netcup (script, servizi systemd, allarme, guida);
  - #464 (7e14f177) documenti vecchi riallineati (runbook Hetzner storico, passo F del bot, voci 5.9);
  - #449 (d9816b6a) R6 regole fisse dell'operatore: struttura vuota e file d'esempio;
  - #465 (4e741caf) CLAUDE.md §3 (6): un solo riepilogo finale, cumulativo e verificato;
  - #467 (9fa54d9e) R6: riserve basse della #463 (segno «non fidato» atomico, pin più pulito).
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
- **Coda notte voce 9** (PR #440, mergiata il 10-12, 564788b8): test del bot #281 V-1/V-2 su `_esito_firma_in_storia` e `recupera_esito_firma` (T78ai–T78am) e fonte dell'esito restituita, il segno nel DB letto una volta; regola invariata. Review #921-CN APPROVATO, merge di main #927-CN; verifica esterna e bot APPROVATO CON RISERVE, solo BASSE e COSMETICHE (test di rifiuto che coprono ma non distinguono dal vecchio codice; commento in `recupera_esito_firma` che non cita la lettura anti-doppione). Merge col sì dell'operatore.

## PR aperte

Elenco controllato su GitHub il 10-12, ricontrollato l'11-12 (`gh api …/pulls?state=open`): mergiate anche #449, #451, #461, #462, #463, #464, poi #465 e #467.

- **#466** CRM: deal per broker, broker attuale e storico dei clienti.
- **#468** Stato: backup cifrato R4 attivo sul Mac (solo documenti).
- **#470** R4: `gas_regole.md` nel backup cifrato (ramo `claude/backup-gas-regole`, sotto-chat di M1, fetta di sicurezza): chiude R-948R6M-2; riserve nella sezione delle riserve.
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
7. CRM, domanda 2 di `reports/crm/domande.md`: obiettivi da decidere insieme prima dei primi messaggi veri ai clienti (quanto guadagnare, ogni quanto scrivere). Risposta parziale il 10-12 (decisione 28: frequenza per cliente, proposte dopo un risultato positivo); restano aperti quanto deve rendere ogni cliente e cosa non proporre mai.
8. `fine-task.md` passo 4: `git add .gas_history.json` non fa nulla (file in `.gitignore`); toglierlo o forzarlo (`git add -f`, ma la cronologia contiene conversazioni) cambia la regola di CLAUDE.md §3 (voce 7a, #446).
9. Pin della memoria (R6 C-pin, R-930CN-5): **applicata da M1 il 10-12, da confermare dall'operatore** (ramo `claude/r6-pin-campi`): oltre a tipo ed esito il pin mostra solo il nome del file scritto, «passo N → fatto|fallito» e l'esito della notte; la prossima azione dei lead non è più testo. Nota: il nome del file è scelto dal modello (alfabeto stretto, ≤60 caratteri), quindi la scelta è un po' più larga di «solo numeri e stati fissi».
10. R5, **da decidere all'acquisto** (M1, 10-12):
   - Backup fuori dal server. Raccomandazione: cifrato, verso lo storage del fornitore o verso il Mac.
   - Claude sul server. Raccomandazione: sì, perché con `GAS_SOLO_OPUS` acceso, senza Claude Gas si ferma.
   - Dettagli nella guida, sezione «Decisioni ancora tue».
11. Le altre aperte (allarme sul telefono, voce da scegliere, lezioni #4-#6, GDPR…): `reports/roadmap.md` §6.

## Riserve aperte (sintesi)

Tutte BASSE o COSMETICHE salvo dove è scritto. Il testo completo è nell'archivio dello storico.

- **#451 R5 server (mergiata l'11-12, 927b3abc), riserve e prove del primo giorno** (sotto-chat di M1, ramo `claude/r5-server-preparazione`): script di installazione, servizi systemd, allarme, guida `reports/guida_server_netcup.md`, suite `tests/test_unit_server.py`.
  Riserve (review #940-R5): R-940R5-1 (`/tmp` privata del bot e compiti che sopravvivono al riavvio) e R-940R5-2 (cartelle sopra la copia di root) corrette nel commit successivo; cosmetiche aperte: `~/server-nuovo` rimasta da un aggiornamento interrotto, valori personalizzati non ricordati tra un giro e l'altro, `timedatectl` da provare sull'immagine Netcup.
  Verifica esterna #451: APPROVATO CON RISERVE, solo BASSE, ora nella guida.
  Prove del primo giorno sul server:
  - `kill -9` del bot: arriva l'allarme? Non è certo che `OnFailure` scatti con `Restart=always`;
  - riavvio del bot con un compito in corso (`KillMode=process`);
  - ripresa al boot (`RemainAfterExit`);
  - `PrivateTmp`.
- **#449, bot sull'head finale 18999bb9** (APPROVATO CON RISERVE, mergiata col sì dell'operatore; fonte: review #969-CN): V-1 BASSA, con `GAS_SOLO_OPUS=0` (non è il default) le risposte del forte che citano le regole (per esempio «chi non contattare») restano nella storia e possono arrivare ai gratuiti: `_finestra_ha_dati_lead` riconosce solo i nomi del CRM, non quelli di `gas_regole.md`; V-2 COSMETICA (base contraddittoria nel diff_sessione della #449).
- **#449, riserve della review #944-R6** (le aveva solo l'handoff, V-1 MEDIA del bot):
  - R-944R6-1 BASSA: con `GAS_SOLO_OPUS=0` la compressione della storia porta nel riepilogo 300 caratteri letti dal file delle regole, e la riflessione può mandarli ai gratuiti;
  - R-944R6-2 BASSA: argomenti JSON con escape (`\u0067as_regole.md`) non riconosciuti dal controllo della finestra (serve un'iniezione);
  - R-944R6-3 BASSA: il doctor dice «OK, nessuna regola» con un file illeggibile o un collegamento rotto.
- **#449, R-948R6M-2 BASSA**: `gas_regole.md` entra nel backup cifrato (decisione di M1 dell'11-12), ramo `claude/backup-gas-regole`; si chiude al merge.
- **#470, secondo passaggio di sicurezza di M1 (11-12)**: OK con 4 BASSE. La 2 (chmod del file facoltativo fuori dal try: se falliva si perdeva tutto il backup) è chiusa nella PR (`_copia_facoltativo`, test della chmod fallita). Restano aperte:
  - S470-1 BASSA: un collegamento al posto di `gas_regole.md` viene seguito al salvataggio (come per `.env`; l'immagine è cifrata);
  - S470-3 BASSA: il ripristino accetta un'immagine con le sole regole, mentre la creazione la rifiuta;
  - S470-4 BASSA: «gas_regole.md non leggibile» finisce nel messaggio sotto «mancavano».
  - R-962R4-1 COSMETICA (review #962-R4): se falliscono sia la chmod sia l'`unlink`, il file resta nella cartella di lavoro e finisce nell'immagine cifrata, mentre il messaggio dice «non leggibile» (caso estremo, cartella 0700 appena creata da Gas);
  - R-962R4-2 COSMETICA: i facoltativi passano prima del ramo `.db`; un facoltativo `.db` futuro verrebbe copiato con `copyfile` invece che con l'API di backup di SQLite (proposta: commento o assert «mai .db» accanto a `FILE_FACOLTATIVI`).
- **Bot sugli head finali di #465 e #467** (review #963-R4-merge, R-963R4M-1):
  - #465 su 2ecd02f3, neutral, APPROVATO CON RISERVE. V-2 BASSA: la riga «Dopo il merge della #442: riavviare…» in «Su main» ripete «Da fare sul Mac» senza il `git pull`. V-3 BASSA: la regola (6) di CLAUDE.md non rimanda all'eccezione del punto (4).
  - #467 su 6742d4dc, success, APPROVATO CON RISERVE. V-1 BASSA (report non allineati) superata; V-2 COSMETICA: lo stato ha 160 righe, contro un tetto di 100.
- **Notte, messaggio del mattino (#444)**: le riserve del filtro del riassunto (R-922R7-*, R-923R7-*, R-925R7-*, R-928R7-*, V-1/V-3/V-7 della verifica esterna #444) sono superate dal 10-12: il filtro è tolto e il messaggio è a lista bianca. Le riserve della review #944-R7 (R-944R7-1 MEDIA, compiti saltati non mostrati; R-944R7-2/3/4 BASSE) sono chiuse nello stesso diff.

- **#454**: R-941R9-1, R-943R9-1 e V-1 della verifica esterna sono chiuse nel ramo (test T115R9e-h e T80R9h, `_codice_stato`, review #944 APPROVATO). Chiuse anche V-1 del bot su 7cb14a47 (ping dei provider nel doctor, T115R9i) e V-2 (descrizione della PR). Resta V-3 COSMETICA: altri `str(e)` fuori scope (riga 5753 e dintorni).
- **R9 #453, bot su 3e66a7a2** (decisione di M1 del 10-12: niente altri giri, da fare nella prossima fetta che tocca `rifletti`): V-1 BASSA, manca un test sulla combinazione «pin non fidato + dentro `clear`» (la chiusa del consiglio, «.» contro «, poi 'clear'.»); V-2 COSMETICA, in `gas rifletti` da terminale il consiglio «'clear'» deve dire «nella chat di Gas».
- **R26 #455, prossima fetta** (decisione di M1 del 10-12: niente altri giri): bot V-1 BASSA, `gas backup` usa lo stesso exit 1 per «niente fatto» e per «locale fatto, off-site fallito» (proposta: exit 2 per il secondo); V-2 COSMETICA, T33i e T33j non cancellano le cartelle temporanee.
- **R7**: R-839-3 COSMETICA; bot #399 V-1 (un compito tagliato dal tetto del giro conta come fallimento suo); ve #399 V-1/V-2 («ko di fila» non azzerato dai guasti esterni, filtro per sottostringa); bot #431 V-1 (niente piano sotto il 10% del tetto del forte o col conto illeggibile, `PIANO_MARGINE_TETTO`); R-898R7-2 (killpg fallito → logging in `_termina_processo`). Limite dichiarato di #402/#408: `claude -p` può finire la richiesta in corso.
- **Mani alla voce**: firma (#435/#438): R-920MV-1 (annullata, PRESA ed ESITO non firmati), R-927MV-1 COSMETICA, R-923MV-1/2 (test del kernel), R-915MV-1/2 COSMETICHE, R-911MV-3 (test della .pub da aggiornare nella PR della chiave), bot #435 V-2, ve #438 V-1/V-2 e V-3 COSMETICA; nel LIMITE H2 e H5. Prima: R-873MV-1, R-881MV-1, R-883MV-1, ve #412 V-1, ve #416 V-2 (il «sì» a voce non riconosce chi parla), R-910MB-2 (guardia sugli import dentro le funzioni), bot #419 V-2 (dopo `PRESA_ORE` avvisi doppi, solo rumore), bot #420 V-2 COSMETICA («ingresso solo list»).
- **Voce**: R-867-1 (modello pronto non scaricato → l'ascolto esce invece di ripiegare), R-857-1 e R-864-2 COSMETICHE, cosmetiche #911-VI, bot #422 V-1/V-2 COSMETICHE; R-813M1-1, bot #390 V-1..V-3, R-810M1-2 (margine da misurare sul Mac).
- **CRM #437**: bot V-1 BASSA e V-2/V-3 COSMETICHE (dettaglio nello storico). **#441**: il «12» scritto a mano in `scripts/crm/installa.sh` (nessun test lo lega a `TOKEN_MIN`); hook «compact» non provato dopo una compattazione vera.
- **Firma #435, bot su b1d9e7cb V-1 BASSA**: la regex del comando in `modules/sviluppo/esiti.py` leggeva «no 3 volte» o «mergia 3 grazie» come comandi. Chiusa dalla PR #445 (mergiata il 10-12, 5b14b1d7): codice solo dopo «mergia» e con l'alfabeto giusto; per una PR con domanda o comando vivo la forma larga («no 412 aspetta») è un NO, «mergia 412 subito» riceve una risposta fissa, mai il modello; `modules/__init__.py` e la sua copia in `__pycache__` al livello 3 (ve #435 V-2). Revisore #939–#943-MV. Riserve aperte della #445: R-939MV-2 e R-941MV-2 BASSE; bot su f029595c V-1 BASSA (l'alfabeto del codice forma parole italiane di 5 lettere: «mergia 3 tutte» riceve un diniego fisso), V-2 BASSA («PR viva» conta anche domande vecchie: «no 12 minuti» può scrivere un NO in più), V-3 COSMETICA; ve #445 su f029595c V-1 BASSA (la coda della forma larga prende anche più righe), V-2 BASSA (`modules/__init__.pyi` al livello 2), V-3 COSMETICA.
- **Bot, regola di merge (#446)**: preesistenti in `scripts/bot_esito.py` — `^\W*FINDING` (`_dopo_finding`, `_gravita_nel_testo`) e `_RISERVA_REGISTRATA` crescono col quadrato su testi patologici (fail-closed: il job può scadere senza pubblicare; `merge_autonomo` ne raddoppia il costo); `decidi` dà APPROVE su «R-12-3 (V-1 MEDIA)» (R-161-1; `merge_autonomo` dice no). Limite dichiarato: `merge_autonomo` è una lista nera, la prosa libera senza parole chiave passa (verifica esterna #446 V-2: valutare una lista bianca).
- **#435, quarta revisione di sicurezza** (portata dalla #442, R-927R2-1, regola 3), due note basse:
  - il NO viene riscritto anche quando nel frattempo è arrivato un ESITO (sicuro, ma confonde);
  - `_rispondi_una` non ricontrolla PR e quando (innocuo).
  G1(4), Gas che ricorda l'ultimo ESITO dopo un MERGIA, non è fatto.
- **Backup cifrato R4 (#452)**: cosmetiche #932 (mutanti vivi su `>=` dell'avviso e su DEL 0x7F, data fissa in un test, la radice è la cartella di gas.py mentre `gas backup` in chiaro usa quella corrente); cosmetiche #929 (con detach fallito la CLI dice [OK], due backup nello stesso secondo si sovrascrivono). Seconda verifica claude.ai (10-12): cosmetiche #934 (un'immagine che si chiama «punto» dà un errore pulito; la copia privata si fa prima del controllo, quindi un file enorme in iCloud riempie il disco fino all'errore; `mkdtemp` fuori dal try in tutte e due le funzioni, c'era già). Provato su un Mac vero solo il ripristino, con `security` finto. Dalla #462: R-954R4-1 BASSA (test: nel caso «link» di `test_cartella_di_lavoro_non_sicura_rifiutata` il bersaglio deve essere 0700, così solo lstat lo ferma); R-954R4-2 BASSA (test: legare la cartella di lavoro del backup a `gas-lavoro`, oggi il mutante «mkdtemp senza dir» nel backup sopravvive); cosmetiche #954 (`prima: dict` senza tipi; il SIG_IGN passa anche a `hdiutil detach` nel finally; eventuali resti della versione #452 nella cartella temporanea di sistema non più puliti; montaggio asincrono completato dopo il controllo `ismount` non riproducibile qui); bot su cb784fc4: V-2 BASSA (un primo segnale che arriva mentre gira già un `finally` di pulizia interrompe `rmtree`: restano file in chiaro parziali in `gas-lavoro` fino al giro dopo, o nella cartella di ripristino; proposta: segnali sospesi durante la pulizia e rilanciati dopo), V-3 BASSA (resti delle versioni prima della #462 nella cartella temporanea non più puliti, nota nella guida; con una /tmp condivisa un altro utente può occupare `gas-lavoro-<uid>`, sul Mac la cartella temporanea è per utente); secondo passaggio claude.ai su 9c0e3ce5, 3 BASSE per una fetta successiva: (1) `_esci` itera su `prima`, che al primo segnale può essere ancora vuoto, deve iterare su `segnali`; (2) una `gas-lavoro-<uid>` dell'utente con permessi più larghi di 0700 blocca il backup per sempre, fare chmod 0700 dopo il lstat; (3) un segnale durante il `rmtree` nel `finally` di `_crea_con_cartella` resta un residuo accettato; cosmetiche #953 (il caso «gestito da chi ci chiama» non ha test; percorso con NUL riceve il messaggio «sincronizzata con iCloud»; livello st_dev/st_ino da solo non provato); APFS vero (maiuscole) non provato. Verifica esterna #462 (solo BASSE): V-2 (cartella vuota 0700 se il segnale arriva tra una mkdir e la sua registrazione), V-3 (pulizia delle `gas-backup-*` solo per mtime: un backup fermo oltre un'ora col Mac in stop può perdere la cartella e fallire). Bot sull'head f7246b00 (APPROVATO CON RISERVE, neutral): V-2 BASSA chiusa in parte dalla #462 (il codice rifiuta iCloud Drive, Documenti e Scrivania; resta aperto il rifiuto di una destinazione dentro la cartella delle copie quando `GAS_BACKUP_CIFRATO_DIR` punta fuori da iCloud, es. Dropbox o Google Drive in `~/Library/CloudStorage`: fetta futura, R-955-2); V-3 COSMETICA (il testo «solo cifre e a-f si rifiuta» non corrisponde al comportamento). Fonte: review #948-CN.
- **Notte #423 e CRM**: R-876-2; bot su 1207b3ef V-1 (un testo col tag esatto può spegnere una notifica); R-868-3 (lock della scheda senza limite di tempo); residuo della voce 9 chiuso dalla #440 (mergiata il 10-12, test T78ai–T78am). Icona del CRM (#436): R-920CRM-1 (percorso dell'immagine non provato con una cartella di Gas che contiene spazi), cosmetiche #919/#920; non provata sul Mac né sull'iPhone.
- **Riallineamento #439 (bot, BASSE, sistemate nella #444)**: frasi superate nell'ultimo_report (sostituito), bacheca che citava #435/#437 come rami aperti, intestazione della roadmap «PR fino alla #441».
- **R6 C-pin (#447, mergiata)**: R-930CN-2 BASSA un tipo di diario inventato dal modello in forma di identificativo (≤40 caratteri `[a-z0-9_]`) passa nel pin pieno, come prima (proposta: lista bianca dei tipi noti); R-930CN-6 chiusa sul ramo `claude/r6-pin-campi` (prossima azione «fissata», mai testo; review #932-CN/#933-CN); R-930CN-3 BASSA l'etichetta [OK]/[KO] nel pin può venire dall'output di uno strumento fidato (solo l'etichetta, mai testo). Bot sull'head 4551e4ce, V-1 BASSA (caso più largo di R-930CN-3): nelle righe del diario senza esito scritto dal kernel l'etichetta [OK]/[KO] del pin può venire dagli argomenti o da testo di terzi (solo l'etichetta, mai testo); proposta: cercare l'esito solo nella parte scritta dal kernel, più un caso in T123a.
- **R6 pin-campi (#463, mergiata)**: R-934CN-2 BASSA (limite dichiarato) una chiave di lead in forma di email può contenere parole e passa intera nel diario; R-935CN-1 BASSA (solo test) il caso «email oltre 80 caratteri» di T125a non arriva al limite dei 80; per le chiavi che non sono email o telefono `ricorda` non ritrova più per testo salvataggi e cambi di stato (proposta: contatto_id nel diario). R-957CN-1 BASSA: il nome di uno strumento inventato dal modello, se ha forma di identificativo, arriva come tipo a entrambi i pin (proposta: solo tipi dello schema o del kernel). R-932CN-3 (nome del file scelto dal modello, solo pin pieno). Cosmetica #957-CN: lo schema di ricorda dice «come lo scrive il promemoria». Chiuse sul ramo `claude/r6-pin-riserve` (review #965-CN, #966-CN): le due BASSE del secondo passaggio di M1, la V-3 della verifica esterna su a1deae39, R-961CN-1/2, il bot su 87200ccf V-1 e su daa4a976 V-1/V-2. Restano da #965/#966-CN: nel cambio di stato il canonico si risolve prima dell'UPDATE (limite, la marcatura separata resta come rete); nessun test sul limite alto della catena di lapidi; nomi in thai o devanagari perdono i segni nel pin (limite dichiarato). Dal secondo passaggio di M1 sulla #467 (BASSE, nessuna correzione chiesta): (1) togliere Mn dopo NFC mutila i nomi in scritture senza forma composta, anche latine non precomposte (es. «Ng»+U+0303; fail-closed, verifica esterna V-3 sulla #467: da confermare con la decisione 9); (2) Cn dipende dalla versione di Unicode del Python (scritto nel docstring); (3) una scrittura contaminata verso una lapide mette il dato sulla lapide e il segno sul canonico; (4) `_ESITO_PIN` non riconosce [IN ATTESA] (nel pin la riga diventa «dettagli con ricorda»); (5) `ricorda` mostra nome e note del lead senza filtro nel risultato dello strumento (non è una regressione; `ricorda` contamina il turno). Su 732104c1 (#467): verifica esterna V-1 BASSA, U+FFFC (So) passa il filtro del pin (aggiungerlo a `_INVISIBILE_PIN`); bot V-1 COSMETICA, con la rubrica letta un `merged_into` verso un id assente dà «non riesco a leggere, riprova» anche se non è un guasto passeggero; manca un test sul limite alto della catena (11 salti).
- **Mergiate il 10-12, riserve finali del bot**: #440 (test di rifiuto che coprono ma non distinguono dal vecchio codice; commento in `recupera_esito_firma` senza la lettura anti-doppione; V-4 COSMETICA); #442 V-2 (un solo tentativo di avviso al giorno) e V-3 (sul Mac i processi col codice vecchio usano il tetto 4,60 e ripetono gli avvisi: vedi «Da fare sul Mac»); #445 V-2 (la forma larga oltre 90 caratteri va al modello); #450 V-1 COSMETICA (commento del passo bubblewrap in ci.yml). Fonte: review #945-CN.
- **R6 prove M1, M2, M4 (#448, mergiata)**: R-942R6-1 BASSA (T121e3 non copre gli argomenti di write_file e send_email parcheggiati: aggiungere `tutti@esempio.it` e `istruzioni.md` ai frammenti); cosmetica di `reports/design_cancello.md` «test di accettazione M4» punto 5 (tetto di 5 scritture CRM superato dalla decisione del 19-10, non segnato).
- **R26 codice d'uscita di `gas backup` (#455, mergiata)**: bot sull'head 7677b8fd APPROVATO CON RISERVE, V-1 COSMETICA (le citazioni della review #936-R26 valevano alla base 7c5b2700, non dopo il merge). Fonte: review #950-CN.
- **Piano di Luca (#434)**: V-1, le tre copie si allineano a mano e lo script del PDF non è nel repo; V-2 COSMETICA.
- **Riserve di ottobre e prima**: per area in `reports/roadmap.md` §5. Quelle MEDIA ancora aperte: V-1 ve #180 / V-2 bot #180 (codice di cancello e firma: doppia verifica, firma solo coi bottoni, decisione presa, da mettere nel codice); V-B e V-C dei controlli di fine lavoro; R-196-1 (bot con strumenti rotti → RIPROVA); R-ve261-2 e R-ve246-5 del lettore web (decisioni dell'operatore).
- **Backup cifrato R4, bot #452 su a98fb620 V-1 BASSA** (fetta successiva, decisione di M1 del 10-12): un ripristino con una CARTELLA scelta a mano dentro Documenti, Scrivania o iCloud Drive non viene rifiutato, e `.env` e memoria finirebbero in chiaro in una cartella sincronizzata. Il default (cartella Inizio) è sicuro.

## Da fare sul Mac (operatore)

- **Subito, una volta (merge del 10-11 dicembre, controllati su GitHub l'11-12: #440, #442 tetto di spesa, #444 messaggio di notte a frasi fisse, #445, #446, #447 e #463 memoria, #448, #449 regole fisse, #450, #451, #452 e #462 backup cifrato, #453, #454, #455, #456, #457, #458, #460, #461, #464, #467 pin e memoria)**: `cd ~/Gas && git pull`, poi riavvio di bot Telegram, server voce e CRM. Senza il pull il Mac gira ancora col codice vecchio (bot #442 V-3: tetto 4,60 e avvisi ripetuti).
- Dopo i merge di Mani alla voce: `GAS_RICHIESTE_AUTORI` nel `.env`, poi riavvio del bot Telegram e del server voce.
- Voce: prova col modello italiano e con le soglie dell'interruzione; togliere dal `.env` una vecchia `GAS_ASCOLTO_SOGLIA_INTERRUZIONE=0.8`, se c'è (bot #400 V-1).
- Firma dei comandi (#435): una volta `python gas.py firma-chiavi`, poi PR con la chiave pubblica in `modules/sviluppo/chiave_comandi.pub` (oggi vuota).
- CRM sull'iPhone: togliere e riaggiungere la dashboard alla schermata Home per l'icona della #436 (sul Mac token, scheda e `installa.sh` fatti, vedi sotto).
- Backup cifrato (R4): password solo ASCII e diversa dalle altre, nel gestore e nel Portachiavi; primo `python gas.py backup cifrato`; prova di apertura col doppio clic e la password del gestore (`reports/setup_backup_cifrato.md`).
- Archivio della conoscenza mai creato (avviso `knowledge_fts` del doctor).

## Fatti sul Mac (CLAUDE.md §3)

- `gasclaude` in `~/.zshrc` dal 14-10, si ferma se manca il token; token `gas-agente` in `~/.config/gas/agente_token` (scade il 2027-01-04). Controllo: `bash scripts/avviso_token_admin.sh` → «OK».
- `.env`: `GAS_CLAUDE_CLI=1`, `GAS_CLAUDE_BIN=/Users/gas/.local/bin/claude`, `GAS_DAILY_TOKEN_BUDGET=1.0`. Timer `com.gas.notte` e catalogo `~/.gas_notte.yaml` dal 22-10.
- Servizi: CRM (LaunchAgent `com.gas.crm`, icona «CRM Gas» sulla Scrivania), ascolto della voce (launchd, `scripts/voce/installa.sh`). Estensione Claude in Chrome installata dal 1-12.
- Sessione dal telefono: `cd ~/Gas && GH_TOKEN=$(cat ~/.config/gas/agente_token) claude remote-control` (29-10).
- CRM: password della scheda `GAS_CRM_SCHEDA_PASSWORD` nel `.env` (impostata dall'operatore a inizio dicembre: «tutto fatto inclusa la password»), token nuovo (6-12, almeno 12 caratteri) e `installa.sh` rilanciato; **copia cifrata giornaliera ATTIVA dal 10-12** in iCloud Drive «Gas CRM (copie cifrate)» (prova di scrittura riuscita). Password `GAS_CRM_BACKUP_PASSWORD` nel `.env` e nell'app Password del Mac (voce «Gas CRM backup»). RISCHIO ACCETTATO dall'operatore il 10-12: la password è comparsa in chat (output del Terminale incollato) e non è stata cambiata. **Prova di ripristino FATTA il 10-12**: `python -m modules.crm ripristina … --dest /tmp/prova_crm.db` → «Database ripristinato», copia aperta con la password e integra, poi cancellata. Nella copia risultavano 0 clienti: giusto, l'operatore non ne ha ancora inseriti (confermato il 10-12).
- Git sul Mac (10-12): una modifica locale a `.claude/agents/memoria_revisore.md` messa da parte con `git stash` («memoria revisore del Mac, 10-12») prima del `git pull`: da guardare con `git stash show -p` e poi tenere o buttare.

## Prossimi passi

1. Prova sul Mac del messaggio del mattino (#444, mergiata il 10-12).
2. Chiave pubblica della firma e accensione di F5 (decide l'operatore).
3. R7/R9: una fetta tecnica senza decisioni (sotto-chat di M1, dicembre).
4. R2: ritarare la stima settimanale del salvavita (`GAS_CLAUDE_CLI_TETTO_USD`) sui dati veri (#442, mergiata il 10-12).
5. R5, server sempre acceso (operatore): lo script è pronto (`reports/guida_server_netcup.md`); manca l'acquisto. Senza server niente notti vere né voce h24.
6. CRM (chat CRM): costruire i deal per broker (decisioni 24, 26, 27: broker attuale più storico, più deal per broker, cifre date dall'operatore all'agente e mai nel repo) e i messaggi al momento giusto (decisione 28). Prima chiedere all'operatore le cifre e decidere come inserirle sul Mac.

## Istituzioni e regole

- Istituzioni A-E e regole di merge: CLAUDE.md §3 e §10. Le «Regole operative vive» R1-R10 di luglio sono nell'archivio; R1 e R2 («merge solo a mano da WSL») sono superate dalla regola di merge di CLAUDE.md §10.

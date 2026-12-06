# STATO PROGETTO GAS

> Fotografia viva dello stato, aggiornata a fine di ogni task. Sotto le 100 righe (CLAUDE.md §11): qui solo ciò che è vivo.
> Ultimo aggiornamento: **2026-12-06** (riallineamento a main 078a32af dopo le PR #395-#438; testo di prima, 1001 righe, integrale in `reports/stato_storico.md`, sezione «Archivio integrale di stato_progetto.md al 2026-12-06»).
> Roadmap: `reports/roadmap.md`. Storico, finding chiusi e riserve vecchie per esteso: `reports/stato_storico.md`. Notizie tra le chat: `reports/bacheca.md`.
> Regola di scrittura: una riga per voce, al massimo 2-3 righe di schermo; il dettaglio va nell'handoff della PR e, quando invecchia, nello storico.

## Su main (078a32af, 6 dicembre)

- **Cervello**: «Sempre Opus» acceso di default (`GAS_SOLO_OPUS`, PR #397): ciò che l'operatore scrive o dice va solo a Claude Opus con `claude -p` (R2 via B, acceso sul Mac dal 27-10); col forte fermo Gas si ferma e lo dice. La cascata gratuita vale solo con `GAS_SOLO_OPUS=0`.
- **R7 Direttore v2**: fette 1-5 fatte. Ripresa dopo un crash (#364) e al boot (#398), stato dei lavori ricorrenti del giro di notte (#399), tetti di tempo duri del sottofondo (#402) e del giro di notte (#408, #427), piano a passi scritto dal forte con `segna_passo` (#426, #431).
- **Giro di notte di Gas** (sul Mac, `gas notte`, timer alle 03:00): firme notturne valide 24 ore, resoconto del mattino, lavori ricorrenti con stato, tetto duro; esito di una firma con la cronologia persa (#423, voce 9 della coda).
- **Voce**: «Hey Jarvis» con accento italiano (modello `ehi_jarvis_it`, #405), ripiego su hey_jarvis e soglia marcata (#407, #422), interruzione misurata in simulazione (#425), legame sha256 del modello (#430). Le prove vere si fanno solo sul Mac.
- **Mani alla voce** (`reports/mani_voce_piano.md`): F2-F4 fatte (#409, #411, #412, #414-#416, #418-#421). Da voce o Telegram: richiesta di sviluppo → issue nel repo privato, avvisi ed esiti su Telegram e a voce, «mergia N» / «no N». F5 (esecutore cloud) pronto ma SPENTO (#417).
- **CRM** (`reports/crm/`): `modules/crm/`, dashboard sempre accesa sul Mac (#403) e dal telefono via Tailscale (#406), scheda clienti offline cifrata (#410, #423), icona (#436); Gas lo usa da Telegram e voce, con firma e solo Opus (#397).
- **Funnel e piano editoriale di Luca**: solo documenti (`reports/funnel/`, #392-#396, #401, #432-#434).
- **Bot di verifica**: la gravità dei finding minori si legge dall'etichetta `V-n (BASSA)` (#424); l'esecutore delle richieste è in `MACCHINA_BOT` (#428).

## PR aperte

- **#435** Mani alla voce, firma Ed25519 dei comandi e delle richieste (la #438 è già unita nel suo ramo). Tocca la macchina del bot: il merge lo decide l'operatore.
- **#437** CRM, token e password della scheda da almeno 12 caratteri (decisione 23 dell'operatore).
- **#413** (codex) sito TradeGasFX, solo documenti, ferma da novembre.

## Problemi dell'ambiente

- **Blocco aperto:** dal 4-12 `verifica-bot` finisce in `startup_failure` su tutte le PR. Causa (diagnosi di M1): GitHub blocca `pull_request_target` sui repo pubblici finché non si configura un'Actions policy (Settings → Actions). Nessuna PR si può mergiare finché l'operatore non la configura. Non rilanciare run, niente commit vuoti.
- Turno di notte automatico dello sviluppo (`trig_01MzUH41idDXVU7isDCNaP19`): ultima partenza riuscita il 27-10, poi ACCESS_DENIED (ultimo tentativo il 5-12); oggi spento. Al suo posto M1 fa un giro autonomo ogni 6 ore (`trig_01XgYNqEfWLGa6zuwwJrFMnw`, dal 6-12) e lancia le sotto-chat (`reports/coda_notte.md`).

## Decisioni che spettano all'operatore

0. Configurare l'Actions policy del repo (Settings → Actions): senza, `verifica-bot` non parte e nessuna PR si mergia.
1. Merge della #435 e accensione di F5: chiave pubblica sul Mac e via dell'operatore (piano Mani alla voce, §7).
2. R-908MV-1: mettere la bacheca dentro `MACCHINA_BOT` (ogni PR di report diventerebbe neutral) oppure togliere la lettura della bacheca dal prompt dell'esecutore.
3. Verifica esterna #415 V-1: «mergia N» vale anche da un vocale Telegram trascritto. Escludere i vocali o chiedere conferma scritta?
4. Scelte già applicate, da confermare (#423): con un backup più vecchio di un `clear` vince il `clear`; per la scheda clienti vince il `.env` sulla variabile della shell.
5. Bot: «alto», «severo», «serio», «elevato» non sono letti come gravità (macchina del bot, bacheca 20-11).
6. Voce: soglie dell'interruzione da scegliere dopo la prova sul Mac (#425); licenza non commerciale dei modelli pronti di openWakeWord (roadmap R8).
7. Le altre aperte (allarme sul telefono, voce da scegliere, lezioni #4-#6, GDPR…): `reports/roadmap.md` §6.

## Riserve aperte (sintesi)

Tutte BASSE o COSMETICHE salvo dove è scritto. Il testo completo è nell'archivio dello storico.
- **R7**: R-839-3 COSMETICA; bot #399 V-1 (un compito tagliato dal tetto del giro conta come fallimento suo); ve #399 V-1/V-2 («ko di fila» non azzerato dai guasti esterni, filtro per sottostringa); bot #431 V-1 (niente piano sotto il 10% del tetto del forte o col conto illeggibile, `PIANO_MARGINE_TETTO`); R-898R7-2 (killpg fallito → logging in `_termina_processo`). Limite dichiarato di #402/#408: `claude -p` può finire la richiesta in corso.
- **Mani alla voce**: R-873MV-1, R-881MV-1, R-883MV-1, ve #412 V-1, ve #416 V-2 (il «sì» a voce non riconosce chi parla), R-910MB-2 (guardia sugli import dentro le funzioni), bot #419 V-2 (dopo `PRESA_ORE` avvisi doppi, solo rumore), bot #420 V-2 COSMETICA («ingresso solo list»).
- **Voce**: R-867-1 (modello pronto non scaricato → l'ascolto esce invece di ripiegare), R-857-1 e R-864-2 COSMETICHE, cosmetiche #911-VI, bot #422 V-1/V-2 COSMETICHE; R-813M1-1, bot #390 V-1..V-3, R-810M1-2 (margine da misurare sul Mac).
- **Notte #423 e CRM**: R-876-2; bot su 1207b3ef V-1 (un testo col tag esatto può spegnere una notifica); R-868-3 (lock della scheda senza limite di tempo); residuo della voce 9: test del bot #281 V-1 e V-2 non scritti. Icona del CRM (#436): R-920CRM-1 (percorso dell'immagine non provato con una cartella di Gas che contiene spazi), cosmetiche #919/#920; non provata sul Mac né sull'iPhone.
- **Piano di Luca (#434)**: V-1, le tre copie si allineano a mano e lo script del PDF non è nel repo; V-2 COSMETICA.
- **Riserve di ottobre e prima**: per area in `reports/roadmap.md` §5. Quelle MEDIA ancora aperte: V-1 ve #180 / V-2 bot #180 (codice di cancello e firma: doppia verifica, firma solo coi bottoni, decisione presa, da mettere nel codice); V-B e V-C dei controlli di fine lavoro; R-196-1 (bot con strumenti rotti → RIPROVA); R-ve261-2 e R-ve246-5 del lettore web (decisioni dell'operatore).

## Da fare sul Mac (operatore)

- Dopo i merge di Mani alla voce: `GAS_RICHIESTE_AUTORI` nel `.env`, poi riavvio del bot Telegram e del server voce.
- Voce: prova col modello italiano e con le soglie dell'interruzione; togliere dal `.env` una vecchia `GAS_ASCOLTO_SOGLIA_INTERRUZIONE=0.8`, se c'è (bot #400 V-1).
- CRM: `GAS_CRM_TOKEN` e `GAS_CRM_SCHEDA_PASSWORD` nel `.env` (oggi almeno 16 caratteri, 12 dopo la #437), poi `git pull` e `bash scripts/crm/installa.sh` (rimette anche l'icona della #436). Sull'iPhone: togliere e riaggiungere la dashboard alla schermata Home per l'icona nuova.
- Archivio della conoscenza mai creato (avviso `knowledge_fts` del doctor).

## Fatti sul Mac (CLAUDE.md §3)

- `gasclaude` in `~/.zshrc` dal 14-10, si ferma se manca il token; token `gas-agente` in `~/.config/gas/agente_token` (scade il 2027-01-04). Controllo: `bash scripts/avviso_token_admin.sh` → «OK».
- `.env`: `GAS_CLAUDE_CLI=1`, `GAS_CLAUDE_BIN=/Users/gas/.local/bin/claude`, `GAS_DAILY_TOKEN_BUDGET=1.0`. Timer `com.gas.notte` e catalogo `~/.gas_notte.yaml` dal 22-10.
- Servizi: CRM (LaunchAgent `com.gas.crm`, icona «CRM Gas» sulla Scrivania), ascolto della voce (launchd, `scripts/voce/installa.sh`). Estensione Claude in Chrome installata dal 1-12.
- Sessione dal telefono: `cd ~/Gas && GH_TOKEN=$(cat ~/.config/gas/agente_token) claude remote-control` (29-10).

## Prossimi passi

1. Actions policy da configurare (operatore, Settings → Actions) per sbloccare `verifica-bot`; poi i merge delle PR in attesa.
2. #435 e accensione di F5 (decide l'operatore).
3. R7/R9: una fetta tecnica senza decisioni (sotto-chat di M1, dicembre).
4. R2: budget di Gas al 20% del limite settimanale al giorno (sotto-chat dedicata).
5. R5, server sempre acceso (operatore): senza server niente notti vere né voce h24.

## Istituzioni e regole

- Istituzioni A-E e regole di merge: CLAUDE.md §3 e §10. Le «Regole operative vive» R1-R10 di luglio sono nell'archivio; R1 e R2 («merge solo a mano da WSL») sono superate dalla regola di merge di CLAUDE.md §10.

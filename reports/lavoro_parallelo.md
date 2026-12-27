# Lavoro in parallelo — due chat sullo stesso repo

> Deciso dall'operatore il 2026-10-20: una chat lavora sul **motore**, l'altra sulla **voce**.
> Fonte unica di queste regole: questo file. Le due chat lo leggono all'avvio.

## Chi fa cosa

| Chat | Area (può toccare) | NON tocca |
|---|---|---|
| **Motore** | `gas.py`, `modules/gate/`, `modules/memory/`, `modules/notte/`, `modules/telegram/`, `brains/`, i loro test | `modules/voice/`, `clients/voice/`, `tests/test_unit_voice_*`, `modules/web/`, `tests/test_unit_web_*` |
| **Voce** | `modules/voice/`, `clients/voice/`, `tests/test_unit_voice_*`, `reports/briefing_architettura_voce.md` | `gas.py`, `modules/gate/`, `modules/memory/`, `modules/notte/`, `modules/telegram/`, `brains/` |
| **Mani** (dal 2026-10-21) | `modules/web/`, `tests/test_unit_web_*`, e in `.github/workflows/ci.yml` SOLO un passo nuovo «web suite» | tutto il resto: zona Motore, zona Voce, gli altri passi di `ci.yml` |

**Tutto il resto** (`tools/`, `scripts/`, `.claude/`, `knowledge/`, `CLAUDE.md`, CI): nessuna delle due chat lo tocca senza chiedere prima all'operatore, che lo assegna a una sola chat.

Se alla chat Voce serve una modifica nella zona del Motore (per esempio un aggancio in `gas.py` o nel cancello per le firme a voce), **non la fa**: la scrive in fondo al suo `reports/ultimo_report.md` sotto «RICHIESTE ALLA CHAT MOTORE», e l'operatore la passa all'altra chat.

## Regole comuni

1. **Un ramo per chat**, una PR per fetta. Mai lavorare sul ramo dell'altra chat.
2. **Prima di iniziare e dopo ogni merge dell'altra chat**: `git fetch origin main` e merge di `origin/main` nel proprio ramo.
3. **File condivisi che vanno in conflitto** a ogni merge, e come risolverli:
   - `reports/handoff.md`, `reports/ultimo_report.md`, `reports/diff_sessione.md`: tenere la versione del **proprio** ramo (sono i log della propria sessione). **Prima di scartare quelle dell'altro lato** (dal 2026-11-21, nota del bot su #394): le sue riserve aperte e le sue «decisioni umane richieste» si riportano in `reports/stato_progetto.md`, se non ci sono già, sennò si perdono.
   - `reports/stato_progetto.md`: unire **a mano**, tenendo le righe di entrambi.
   - `.claude/agents/memoria_revisore.md`: tenere **entrambe** le righe nuove, in ordine di numero.
   - `reports/bacheca.md` (dal 2026-11-21): tenere le notizie di **entrambi** i lati, in ordine di data, la più nuova in cima.
4. **Numeri delle review**: possono sovrapporsi tra le due chat. Nei report si scrive sempre «review #N (chat Motore)» o «review #N (chat Voce)».
5. Tutte le altre regole di `CLAUDE.md` valgono per entrambe: revisore prima di ogni commit nel perimetro, verifica esterna a fine fetta, merge solo con l'ok dell'operatore o con un APPROVATO pulito del bot, risposte brevi.
6. **Comandi sul Mac dalla chat CRM** (decisione dell'operatore del 2026-12-22, data nella chat CRM: «è da un po che i comandi puoi svolgerli in autonomia sul pc come nella chat co-work. con tutte le precauzioni però puoi»): quando il Mac è collegato alla sua sessione via Remote Control, la chat CRM (`claude/nifty-galileo-3k7kbm`) lancia da sé i comandi del proprio lavoro (riavvio di `com.gas.crm`, controlli, comandi del CRM), come M1 (CLAUDE.md §3, «Comandi sul Mac li esegue l'agente»), e con le stesse precauzioni: un installatore che tocca segreti, token o un servizio nuovo aspetta il sì dell'operatore, e ogni configurazione del Mac va subito in `reports/stato_progetto.md`. Il `git pull` in `~/Gas` sposta il codice di TUTTI i servizi del Mac (voce, `com.gas.telegram`, `com.gas.sottofondo`, CRM): la chat CRM lo fa solo se al CRM serve codice nuovo, e subito dopo aggiorna la riga «Sul Mac il codice è a …» di `reports/stato_progetto.md`, scrive in bacheca a quale commit è il Mac e quali servizi di altre zone hanno codice nuovo da riavviare (CLAUDE.md §3, punto 6); quelli li riavvia M1, salvo richiesta dell'operatore. Le altre sotto-chat continuano a chiedere i comandi a M1. La riga corrispondente di CLAUDE.md §3 (sì dell'operatore del 2026-12-24, decisione 41 di `reports/crm/decisioni.md`) arriva con la PR #558, che mergia l'operatore (CLAUDE.md è nella macchina del bot, che su quelle PR lascia decidere l'operatore); da lì CLAUDE.md rimanda a questa regola per i dettagli.

## Permessi di fetta (assegnati dal coordinatore M1)

- **2026-12-18 — sotto-chat voce di M1, R8 fetta 4 (client che usano i token di sessione)**: M1 autorizza a toccare `clients/voice/` (ascolto del Mac, proxy della pagina) e `scripts/voce/` per questa fetta, finora esclusi per questa sotto-chat. `GAS_VOICE_SOLO_SESSIONE` resta spento di default: lo accende l'operatore dopo la prova sul Mac. Il permesso vale solo per questa fetta.
- **2026-12-18 — sotto-chat di M1, fetta SIGTERM dei client voce (ramo `claude/voce-sigterm-client`)**: M1 assegna questa fetta su `clients/voice/` (`sessione_voce.py`, `ascolto.py`, `browser_server.py`) e sui test della voce: SIGTERM → uscita ordinata con chiusura della sessione, riserve bot #501 V-1 e V-2, R-1014S-1. Fuori: `modules/telegram/` e `scripts/` (altre PR), compreso il plist `scripts/voce/`. Il permesso vale solo per questa fetta.

## Compito della chat Mani (assegnato dall'operatore il 2026-10-21)

Roadmap **R6, primo pezzo: «leggere il web»**, costruito come modulo a sé, senza agganciarlo a Gas.

1. `modules/web/`: una funzione `leggi_pagina(url) -> dict` che scarica UNA pagina e ne restituisce il testo pulito. Regole: solo `http`/`https`; niente indirizzi interni (localhost, 10.x, 192.168.x, 169.254.x, IPv6 locali, anche dopo la risoluzione DNS e dopo ogni redirect); tempo massimo e dimensione massima fissi; niente cookie, niente JavaScript; il testo esce SEMPRE marcato «NON FIDATO» e troncato; mai eccezioni verso chi chiama (errore → dizionario con `ok: False` e motivo).
2. `tests/test_unit_web_*.py`: test con un server finto locale e DNS finto, zero rete vera.
3. In `ci.yml` un solo passo nuovo «web suite» che lancia quei test.
4. Fuori area: l'aggancio come strumento di Gas (lista strumenti in `gas.py`, livello nel cancello, voce nel diario) **non lo fa**: lo scrive in fondo al suo `reports/ultimo_report.md` sotto «RICHIESTE ALLA CHAT MOTORE».
5. Ramo proprio (`feat/mani-web-…`), una PR, revisore prima di ogni commit (sicurezza: anche verifica esterna), numero review con «(chat Mani)».

Prompt da incollare nella chat nuova:

> Chat Mani di Gas. Leggi CLAUDE.md e reports/lavoro_parallelo.md (sezioni «Chi fa cosa» e «Compito della chat Mani»). Crea un ramo tuo da origin/main e fai il compito, di fila, senza chiedere. Tocca SOLO la tua area. Numero review: il più alto in memoria_revisore.md +1, con «(chat Mani)».

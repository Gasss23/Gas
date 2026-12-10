# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-06 — Riallineamento di roadmap, stato e coda a main (sotto-chat di M1, parte 1). Ramo `claude/riallinea-roadmap-dic`, ricostruito su main c81f30f2 (prima partiva da 078a32af).

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #439 (https://github.com/Gasss23/Gas/pull/439). Numero e URL presi dalla risposta JSON di `gh api -X POST repos/Gasss23/Gas/pulls` (GraphQL non disponibile in questa sessione). Il merge lo fa M1, secondo la regola di CLAUDE.md §10.
2. Il ramo è stato ricostruito su main c81f30f2 (niente merge di main, che avrebbe portato codice del motore nel commit e chiesto un'altra revisione): un commit nuovo coi soli `reports/`, poi un merge del ramo di prima con la strategia `ours` (`c7a644c5`, nessun cambiamento: tiene la storia e permette un push normale). I commit di prima restano nella storia; il loro testo è superato da quello nuovo.

Riserve e decisioni della PR #435 (handoff di main sostituito da questo) riportate in `reports/stato_progetto.md`; prima, allo stesso modo, quelle della #436 (regola 3 di `reports/lavoro_parallelo.md`): R-920CRM-1 BASSA, cosmetiche #919/#920, icona non provata su Mac e iPhone, passi sul Mac dopo il merge.

---

## §1 SCOPE & ESITO FETTE

- **Fetta 1 — Roadmap riallineata** (`reports/roadmap.md`): `FATTA`. R2, R3, R7 (fette 1-5 fatte, «da mergiare» tolto), R8 (modello italiano), R10 (Mani alla voce), R11 (CRM e funnel), capitoli 0, 3, 5, 6.
- **Fetta 2 — `stato_progetto.md` sotto le 100 righe**: `FATTA` (79 righe). Testo di prima integrale in fondo a `reports/stato_storico.md`, verificato riga per riga con uno script (uguale salvo i titoli, scesi di un livello).
- **Fetta 3 — Bacheca, regola 5**: `FATTA`. 10 notizie in «Chiuse», una riconfermata, tre nuove.
- **Fetta 4 — Coda di notte**: `FATTA`. Turno automatico `trig_01MzUH41idDXVU7isDCNaP19` in ACCESS_DENIED dal 27-10 (ultimo tentativo il 5-12), disattivato, sostituito da M1 con le sotto-chat.
- **Fetta 7 — Merge di main 94f01b80 (#443)**: `FATTA` (`e0676095`), conflitti solo nei report risolti con la regola 3 (decisioni e riserve della #443 nello stato snello).
- **Fetta 6 — Ricostruzione su main c81f30f2**: `FATTA`. Stato snello aggiornato con #435, #437, #438, #441; righe nuove dello stato lungo di main in fondo allo storico; bacheca unita (notizie di main tenute, blocco del bot chiuso).
- **Fetta 5 — Aggiunte chieste da M1**: `FATTA` (era il commit `4cc271b7`, ora dentro il commit unico). Blocco di `verifica-bot` con la causa (Actions policy) in bacheca, stato, roadmap; giro autonomo di M1 ogni 6 ore (`trig_01XgYNqEfWLGa6zuwwJrFMnw`, verificato acceso con lo strumento delle attività programmate) in stato e coda.
- **Parte 2 — fetta tecnica R7/R9**: `DEFERITA — va in una PR separata` (ramo `claude/r7-r9-…`), come chiesto da M1.

---

## §2 GIT DIFF --STAT (sessione)

```
 reports/bacheca.md        |   27 +++++-----
 reports/coda_notte.md     |   12 +++--
 reports/diff_sessione.md  |   20 +++----
 reports/handoff.md        |  n/d
 reports/roadmap.md        |   61 ++++++++++++---------
 reports/stato_progetto.md | 1083 ++++++++++++++++++++++++++---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
 reports/stato_storico.md  | 1029 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
 reports/ultimo_report.md  |   28 +++++-----
```

NB: regola «n/d» — il conteggio di `reports/handoff.md` non è misurabile mentre lo si scrive, quindi la sua riga dice `n/d` e la riga di totale è tolta. Gli altri conteggi vengono da `git -c core.quotePath=false diff --cached --stat=400 94f01b80a6cce105531a6385a91e81db1a4a6b81` coi report in stage.

## §3 GIT LOG --ONELINE (sessione)

```
e0676095 Merge di origin/main (94f01b80, #443 CRM) nel ramo della #439: conflitti solo nei report (regola 3: novità della #443 nello stato snello, righe nuove dello stato lungo in fondo allo storico, roadmap unita)
c6aedda8 docs(fine-task): report di fine task del riallineamento, ramo ricostruito su main c81f30f2 (PR #439)
c7a644c5 Merge del ramo di prima (cc6564b9) col contenuto nuovo: ramo ricostruito su main c81f30f2, il testo di prima è superato (strategia ours, niente da prendere)
9168586f docs(riallineamento): roadmap, stato e coda allineati a main (PR #395-#441); stato_progetto sotto le 100 righe, storico integrale in stato_storico; bacheca ripulita; blocco del bot chiuso e giro di M1 ogni 6 ore
cc6564b9 docs(fine-task): report di fine task aggiornati dopo le aggiunte di M1 (PR #439)
4cc271b7 docs(riallineamento): blocco di verifica-bot (Actions policy da configurare) e giro autonomo di M1 ogni 6 ore, su richiesta di M1
70ea995b docs(fine-task): report di fine task del riallineamento (PR #439)
5653f026 docs(riallineamento): roadmap, stato e coda allineati a main (PR #395-#438); stato_progetto sotto le 100 righe, storico integrale in stato_storico; bacheca ripulita
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

Nessun diff motore, revisore non richiesto: la sessione tocca solo `reports/`, fuori dal perimetro di review (`.claude/perimetro_review.txt`).

## §5 DELTA TEST DEL MOTORE

Nessuna modifica a gas.py/tests/.

## §6 STATO CI

Run del ramo alla scrittura (`gh api …/actions/runs?branch=claude/riallinea-roadmap-dic`):

```
47716404046	verifica-bot	completed/success	c6aedda8
47716402679	CI	completed/success	c6aedda8
47709160105	verifica-bot	completed/startup_failure	cc6564b9
47709158296	CI	completed/success	cc6564b9
```

Mappatura commit → run:
- `c6aedda8` (fine-task del 6-12): run elencate qui sopra.
- `9168586f`, `c7a644c5` (merge `ours`): nessuna run su questi SHA (pushati insieme a `c6aedda8`, che è la testa testata).
- `e0676095` (merge di main 94f01b80): run non ancora disponibile alla scrittura dell'handoff.
- commit di fine-task (questo file): run non ancora disponibile alla scrittura dell'handoff.
- Storia di prima (`5653f026`, `70ea995b`, `4cc271b7`, `cc6564b9`): CI `success`; `verifica-bot` in `startup_failure` durante il blocco chiuso il 6-12.

## §7 RISERVE APERTE

- La sintesi delle riserve in `reports/stato_progetto.md` è fatta a mano (voci di novembre-dicembre e MEDIA ancora aperte di ottobre): le riserve vecchie non sono state riverificate una per una nel codice. Il testo completo resta nell'archivio di `reports/stato_storico.md` e, per area, nel capitolo 5 della roadmap.
- Al prossimo merge di main nei rami aperti (#435, #437) il conflitto su `reports/stato_progetto.md` è sicuro: notizia in bacheca con la regola per risolverlo.

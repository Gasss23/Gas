# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-18 — tono e «non contattare» nel CRM (richiesta di M1 dopo la #522: tono all'operatore, docstring, segno fisso; sotto-chat di M1)

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #523 (https://github.com/Gasss23/Gas/pull/523) secondo CLAUDE.md §10 (la mergia M1).
2. Dopo il merge, sul Mac: `git pull` in `~/Gas` e riavvio del CRM (`com.gas.crm`).
3. Da confermare dall'operatore: sul tono (tu o lei) vincono le sue regole fisse (scelta di M1).

---

## §1 SCOPE & ESITO FETTE

- **Fetta 1 — tono all'operatore** (bot #522 V-2): `FATTA`.
- **Fetta 2 — segno fisso «non contattare»** (R-1050-1, V-1 di bot e verifica esterna sulla #522): `FATTA`.
- **Fetta 3 — docstring sulla minimizzazione** (verifica esterna #522 V-2): `FATTA`.
- **Fetta 4 — riserve della #522 nello stato**: `FATTA`.
- **R-1051-1** (controllo ripetuto dopo `pulisci`): `DEFERITA — direttiva di M1: le basse nuove vanno nello stato`.

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |   2 ++
 modules/crm/scrittore.py           |  35 +++++++++++++++++++++++++----------
 reports/crm/guida.md               |   2 +-
 reports/diff_sessione.md           |  15 +++++++--------
 reports/handoff.md                 | n/d
 reports/stato_progetto.md          |   8 +++++---
 reports/ultimo_report.md           |  21 ++++++++++++---------
 tests/test_unit_crm.py             |  34 ++++++++++++++++++++++++++++++++--
```

NB: regola «n/d» — il conteggio di `reports/handoff.md` non è misurabile al momento della scrittura; riga di totale tolta.

## §3 GIT LOG --ONELINE (sessione)

```
9c2c66a1 crm: sul tono vince l'operatore, segno fisso per chi non contattare
bb82ef51 chore(revisore): memoria review #1051 — APPROVATO CON RISERVE
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione. Il commit del codice è stato revisionato sopra 9ac63648 (head della #522) e poi ribasato su main dopo il merge della #522 (7cc4dbf6), senza cambiare il diff (sha256 del diff revisionato e970f65a).

## §4 VERDETTO DEL REVISORE (per commit motore)

Commit 9c2c66a1 — review #1051 (verdetto integrale):

## VERDETTO: APPROVATO CON RISERVE

Review #1051. Diff staged su `claude/crm-regole-tono` sopra 9ac63648: 2 file, +57/−12. Lo sha256 del diff è e970f65a, uguale prima e dopo la review, e il worktree coincide con l'indice. Letture fatte prima della review: CLAUDE.md (sez. 1, 5, 8, 9, 10), le sezioni utili di reports/stato_progetto.md e le lezioni recenti della memoria (#1040-#1050, compresa la lezione della #1050 sul rifiuto del modello).

**Elementi del diff esaminati**
- `modules/crm/scrittore.py:299`: controlla `SEGNO_NON_CONTATTARE in str(grezzo or "").upper()` e alza ErroreCRM prima di `pulisci`. Rischi esaminati:
  - ordine rispetto a conto e tentativi;
  - `grezzo` None;
  - falsi positivi.
  
  Esito: ok, con la riserva R-1051-1. Il controllo sta dopo il `finally` che registra il costo (`modules/crm/scrittore.py:296`) e dopo il tentativo segnato nella transazione del tetto (`modules/crm/scrittore.py:277`). Se `chiedi` solleva, il controllo non si raggiunge e `grezzo` non serve. Ho provato un messaggio vero con «non contattare» scritto con lo spazio: passa, quindi niente falso positivo (il segno ha il trattino basso).
- `modules/crm/scrittore.py:95`: `INTESTAZIONE_REGOLE` dice che sul tono e sul registro vince l'operatore e che le regole inviolabili restano sopra. Chiede il segno con una f-string sulla costante di `modules/crm/scrittore.py:94`. Rischio esaminato: che il tono permesso all'operatore allenti le regole inviolabili. Esito: ok. «dando del tu» sta nel preambolo e non nella lista inviolabile; promesse, perdite, urgenza, domanda finale e firme restano protette.
- `modules/crm/scrittore.py:150`: il segno arriva a Opus solo quando ci sono regole scritte, ma il controllo a `modules/crm/scrittore.py:299` vale sempre. Rischio esaminato: un segno senza regole. Esito: ok, si sbaglia dalla parte sicura (rifiuto). Il mutante «controllo solo con regole» viene ucciso dal test, che gira senza `gas_regole.md`.
- `modules/crm/scrittore.py:11`: la docstring sulla minimizzazione ora dice «dalla scheda mai…», con l'eccezione delle regole scritte dall'operatore. Esito: ok. «così com'è» è approssimato: `leggi_regole_fisse` (`gas.py:685`) toglie i commenti e applica un tetto, ma i dati arrivano come scritti.
- `tests/test_unit_crm.py:2357`: nuovo `test_scrittore_non_contattare`. Prova 4 forme del segno (`tests/test_unit_crm.py:2369`): messaggio invariato, tentativi pari a n, consumo pari a 0,01·n, nessun evento «proposta» (`tests/test_unit_crm.py:2377`), e un messaggio normale che passa. Rischio esaminato: un'asserzione vuota. Esito: ok, `test_scrittore_opus` vede lo stesso conto a 1 nel caso positivo.
- `tests/test_unit_crm.py:2345`: asserzioni su tono e segno in `test_scrittore_regole_fisse`. Esito: ok, uccidono i mutanti «intestazione senza tono» e «intestazione senza segno».
- Contesto: l'unico chiamante, `modules/crm/server.py:832`, è un'azione dell'operatore. `modules/crm/server.py:856` trasforma ErroreCRM in un 400 col motivo, quindi l'operatore vede «le regole fisse dicono di non scrivere a questo cliente». §9 resta rispettato.

**Prove eseguite**
- Suite CRM: 243 passed, rilanciata da me.
- 12 mutanti, in una copia del repo nello scratchpad: 10 uccisi. Erano: controllo tolto, `upper` tolto, `lower` al posto di `upper`, `startswith` dopo `strip`, uguaglianza esatta, controllo solo con regole, `return` al posto di `raise`, segno con lo spazio, intestazione senza segno, intestazione senza tono.
- Due mutanti restano vivi:
  - «controllo dentro il try prima del finally»: equivalente, perché `except ErroreCRM: raise` e il `finally` registrano comunque il costo;
  - «controllo dopo pulisci»: cambia solo il messaggio d'errore quando la risposta contiene anche una parola vietata o è troppo lunga. Un test tipo «NON_CONTATTARE … perdite» lo ucciderebbe.

**Riserve**
- **R-1051-1 BASSA**: il controllo sul testo grezzo non vede il segno spezzato da un carattere di controllo che `pulisci` poi toglie (`modules/crm/scrittore.py:175`). Sondato: con la risposta «NON_\x07CONTATTARE» viene salvato come messaggio «NON_CONTATTARE». Quindi «il segno non diventa mai un messaggio» (`modules/crm/scrittore.py:23`, commento a `modules/crm/scrittore.py:299`) non è assoluto. È molto improbabile da Opus e l'operatore approva comunque ogni messaggio. Correzione suggerita: ripetere lo stesso controllo su `testo` dopo `pulisci`, oppure su una forma con sole lettere come fa `_forme_confronto`. Così si uccide anche il mutante «dopo pulisci».
- **R-1051-2 COSMETICA**, tre punti:
  - E302 a `tests/test_unit_crm.py:2383`: c'è una sola riga vuota prima di `test_tetto_degli_eventi_atomico`. La «1 dopo» di R-1050-2 si è spostata, non è chiusa; le 3 righe di prima invece sono sistemate (flake8).
  - Il commento a `modules/crm/scrittore.py:92` («vengono DOPO e non scavalcano quelle qui sopra») ora contraddice la precedenza sul tono. Le due righe nuove lo staccano da `INTESTAZIONE_REGOLE`.
  - «decisione di M1, 18-12» nella docstring attribuisce la scelta alla chat coordinatrice, non all'operatore. Va a favore delle regole dell'operatore, ma non è una sua decisione registrata.

**Limite dichiarato (non è una riserva)**: le varianti «NON CONTATTARE» con lo spazio, con uno zero-width, o una frase di rifiuto in chiaro passano come messaggio (sondato). È la «rete affidata al modello» che la docstring dichiara.

**Rischio escluso**: non ho verificato il comportamento reale di Opus con le regole vere, cioè se risponde davvero solo `NON_CONTATTARE` o una frase. Servirebbe una chiamata reale a `claude -p` con l'abbonamento, che non è disponibile in dev; ho sondato solo con risposte finte. Non ho lanciato suite fuori dal CRM: il diff tocca solo `modules/crm/scrittore.py` e `tests/test_unit_crm.py`, e nessun altro test usa lo scrittore.

**Coerenza col progetto**: niente slicing della history, nessuna simulazione di tool in produzione (`_ClaudeFinto` è un finto di test). Cap e guardrail intatti. Il diff non tocca gas.py, scripts/ né file della #518/#519. Regola dei modelli invariata: regole e dati vanno solo a Opus.

**Memoria**: riga #1051 e una lezione aggiunte in `/home/user/Gas/.claude/agents/memoria_revisore.md`, committate da sole con `scripts/commit_memoria_revisore.sh` (06832d5d). Il diff staged non è stato committato ed è intatto (sha256 e970f65a).

File utili:
- `/home/user/Gas/modules/crm/scrittore.py`
- `/home/user/Gas/tests/test_unit_crm.py`
- `/tmp/claude-0/s/503663808920/scratchpad/mut1051_run.py` (mutanti)
- `/tmp/claude-0/s/503663808920/scratchpad/sonda1051.py` (sonde)

## §5 DELTA TEST DEL MOTORE

- `gas.py` non toccato.
- `tests/test_unit_crm.py`: 1 test nuovo (`test_scrittore_non_contattare`) e asserzioni nuove in `test_scrittore_regole_fisse`; suite CRM 243 passed (`243 passed in 59.02s`), rilanciata anche dal revisore (243 passed).
- Nessun FAIL.

## §6 STATO CI

Run del branch `claude/crm-regole-tono` alla scrittura (`gh api …/actions/runs?branch=claude/crm-regole-tono`):

```
50393538690 verifica-bot 9c2c66a1 completed skipped
50393528988 CI 9c2c66a1 in_progress null
```

Mappatura commit→run:
- 9c2c66a1 (head del push): run CI 50393528988, in corso alla scrittura dell'handoff; verifica-bot 50393538690 skipped (etichetta `verifica` non ancora messa).
- bb82ef51: nessuna run su questo SHA (pushato insieme all'head; il suo albero è compreso in quello di 9c2c66a1).
- Commit di fine-task (questo handoff): run non ancora disponibile alla scrittura dell'handoff.

## §7 RISERVE APERTE

- R-1051-1 BASSA: il segno spezzato da un carattere di controllo (che `pulisci` toglie) non si vede sul testo grezzo e diventa messaggio «NON_CONTATTARE». Improbabile da Opus; il messaggio resta da approvare. Correzione: rifare il controllo dopo `pulisci`.
- R-1051-2 COSMETICA: una riga vuota sola prima di `test_tetto_degli_eventi_atomico`; commento sopra `INTESTAZIONE_REGOLE` non aggiornato alla precedenza sul tono; «decisione di M1» nella docstring.
- Limite dichiarato: «NON CONTATTARE» con lo spazio o una frase di rifiuto passano come messaggio (rete affidata a Opus).
- Non verificato: Opus vero con regole vere.

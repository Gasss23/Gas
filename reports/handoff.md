# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-18 — regole fisse nelle riscritture del CRM (richiesta di M1: riserve della #521 nello stato, poi un punto di autonomia della roadmap fuori dai file della #518/#519; sotto-chat di M1)

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #522 (https://github.com/Gasss23/Gas/pull/522) secondo CLAUDE.md §10 (la mergia M1).
2. Dopo il merge, sul Mac: `git pull` in `~/Gas` e riavvio del CRM (`com.gas.crm`).

---

## §1 SCOPE & ESITO FETTE

- **Fetta 1 — riserve della #521 nello stato**: `FATTA`. Bot (pullrequestreview-6418037064) V-1/V-2 e verifica esterna (issuecomment-7853333524) V-1/V-2/V-3, #521 tra le mergiate (0f45bf60).
- **Fetta 2 — regole fisse nelle riscritture del CRM** (R6): `FATTA`. `sistema(radice)` in `modules/crm/scrittore.py`, `GAS_CRM_REGOLE=0` le spegne; test `test_scrittore_regole_fisse`.
- **R-1050-1** (segno fisso per un rifiuto di Opus): `DEFERITA — direttiva di M1: le basse nuove vanno nello stato; limite scritto nella guida del CRM`.

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |   2 ++
 modules/crm/scrittore.py           |  40 ++++++++++++++++++++++++++++++++++++++--
 reports/crm/guida.md               |   3 ++-
 reports/diff_sessione.md           |  15 ++++++++-------
 reports/handoff.md                 | n/d
 reports/roadmap.md                 |   2 +-
 reports/stato_progetto.md          |   9 +++++----
 reports/ultimo_report.md           |  19 +++++++++----------
 tests/test_unit_crm.py             |  58 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
```

NB: regola «n/d» — il conteggio di `reports/handoff.md` non è misurabile al momento della scrittura; riga di totale tolta.

## §3 GIT LOG --ONELINE (sessione)

```
85961195 crm: regole fisse dell'operatore anche nelle riscritture con Opus
5c92b39d chore(revisore): memoria review #1050 — APPROVATO CON RISERVE
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

Commit 85961195 — review #1050 (verdetto integrale):

## VERDETTO: APPROVATO CON RISERVE

Review #1050 sul diff staged del ramo `claude/autonomia-dopo-521` (base 0f45bf60): 2 file, +96/−2. Lo sha256 del diff staged è 2b67e613, uguale prima e dopo la review; per i file del perimetro indice e working tree coincidono. Prima della review ho letto CLAUDE.md, `reports/stato_progetto.md` (sezioni R6, CRM e riserve, in modo mirato) e `.claude/agents/memoria_revisore.md` (intestazione e le lezioni su R6, CRM, mutanti e import pigro: il file è di 1,8 MB e non l'ho letto tutto).

**Elementi del diff esaminati**
- `modules/crm/scrittore.py:124` — `sistema(radice)` mette prima `SISTEMA`, poi `INTESTAZIONE_REGOLE`, poi `<regole_operatore>…</regole_operatore>`. Le regole le legge `gas.leggi_regole_fisse`, importata al momento della chiamata.
  - Rischi esaminati: precedenza, §9, dati nel log.
  - Esito: ok. Il try copre import e lettura, e il log scrive solo il tipo dell'errore. Una lettura che salta, un file assente o un file con solo titoli lasciano il solo `SISTEMA`.
- `modules/crm/scrittore.py:86` — `INTESTAZIONE_REGOLE` è propria del CRM e diversa da quella del kernel: dice che le «regole che non si violano mai» del copywriter restano sopra.
  - Esito: ok. È coerente con «robustezza prima di potenza»: il filtro `pulisci` resta comunque nel codice.
- `modules/crm/scrittore.py:118` — `regole_accese()` con strip e lower. Spengono solo 0, false, off, no; vuoto o valori ignoti lasciano le regole accese.
  - Esito: ok. Il default acceso è dichiarato.
- `modules/crm/scrittore.py:269` — `riscrivi` usa `sistema(radice)`, cioè la stessa cartella del conto del forte.
  - Rischio esaminato (regola dei modelli): le regole possono contenere dati di persone.
  - Esito: ok. L'unico chiamante di produzione, `modules/crm/server.py:832`, chiama senza `chiedi`, quindi passa sempre da `disponibile()`, che vuole Opus. La chiamata sta dopo `segna_evento_entro_tetto` e non solleva mai.
- `tests/test_unit_crm.py:2296` — `test_scrittore_regole_fisse`. Ho fatto 17 mutanti sull'indice esportato e ne sono stati uccisi 16:
  - regole prima di `SISTEMA` (`tests/test_unit_crm.py:2328`);
  - interruttore tolto, oppure `regole_accese` sempre vera (`tests/test_unit_crm.py:2337`);
  - try tolto e `except OSError` al posto di `Exception` (`tests/test_unit_crm.py:2347`);
  - intestazione del kernel al posto di quella del CRM; `if not regole` tolto; `sistema(ROOT)` al posto di `sistema(radice)`; il vecchio `SISTEMA` diretto;
  - `_SPENTO` senza "0" o senza "no", oppure con ""; senza strip; senza lower; senza i segni `<regole_operatore>`; frase sulla precedenza tolta.
  - L'unico vivo: il log con `str(e)` invece del tipo, che oggi non si raggiunge.
  - Esito: ok.
- `tests/test_unit_crm.py:2334` — i dati del cliente nel messaggio user restano identici con e senza regole, e i messaggi restano 2.
  - Esito: ok. Le regole stanno solo nel system.

Test: suite CRM rilanciata, 242 passed.

**Riserve**
- **R-1050-1 BASSA**: la regola «chi non contattare» arriva al copywriter, ma l'intestazione non dice a Opus cosa fare se il cliente è nella lista.
  - Sonda: con regole «Chi non contattare: Mario Rossi…» e una risposta di rifiuto («Non scrivo questo messaggio: Mario è nella lista…»), il testo passa `pulisci` e viene salvato come messaggio al cliente. Gli vengono aggiunte la nota sul rischio e la riga STOP, il testo standard viene sostituito, lo stato resta `da_approvare`.
  - Mitigazione: l'operatore approva ogni messaggio e l'invio su WhatsApp è manuale.
  - Correzione consigliata: chiedere a Opus un segno fisso, che il codice traduce in `ErroreCRM` («resta il testo di prima»); oppure dichiarare il limite in docstring e guida.
- **R-1050-2 COSMETICA**:
  - `reports/crm/guida.md` dice ancora «mai telefono, email, cognome» e lascia implicito che quello che si scrive nelle regole va a Opus. Ho verificato con una sonda: cognome e telefono scritti in `gas_regole.md` arrivano a Opus nel system. È consentito dalla regola dei modelli ed è dichiarato in docstring, ma va detto in chiaro anche nella guida.
  - In `tests/test_unit_crm.py` ci sono 3 righe vuote prima del test nuovo e 1 sola dopo (in CI non c'è lint).
  - Il mutante del log con `str(e)` resta vivo.
  - Nella docstring di `scrittore.py`, il «(tono, canali, cosa vendi)» si può leggere come riferito alle regole del copywriter.
  - Le modifiche alla guida sono due righe (una cambiata e una nuova nella tabella), non una.

Nota: la fetta chiude R-939R6-3 (BASSA, review #939-R6, «regole assenti nel CRM scrittore»). Va scritto nell'handoff e nello stato.

**Rischi esplicitamente esclusi**
- Comportamento reale di Opus con regole vere: non verificato, in dev non c'è l'abbonamento per `claude -p`. Non so quindi se rispetta davvero la precedenza `SISTEMA` > regole, né cosa sceglie tra «dando del tu» e un eventuale «dai del lei». Ho provato solo il testo inviato.
- Cartelle diverse: il kernel legge `gas_regole.md` dalla cartella da cui è avviato (`gas.py:1979`), il CRM dalla cartella del repo (`modules/crm/scrittore.py:55`). Se Gas venisse avviato fuori da `~/Gas` le due letture divergerebbero. Non l'ho verificato sul Mac né sul server; è la stessa scelta già fatta per il conto.
- Suite del kernel non rilanciata: il diff non tocca `gas.py`.

**Memoria del revisore**
- Ho aggiunto la riga contatore #1050 e una lezione nuova: con regole che possono dire «non farlo» dentro un prompt che genera testo, va sondata la risposta di rifiuto del modello.
- È committata da sola con `scripts/commit_memoria_revisore.sh` (5c92b39d, rc 0). Il diff staged non è stato committato ed è intatto (sha256 2b67e613).

File rilevanti:
- /home/user/Gas/modules/crm/scrittore.py
- /home/user/Gas/tests/test_unit_crm.py
- /home/user/Gas/reports/crm/guida.md
- /home/user/Gas/.claude/agents/memoria_revisore.md
- Script dei mutanti: /tmp/claude-0/s/503663808920/scratchpad/mut1050/run.py
- Sonda del rifiuto: /tmp/claude-0/s/503663808920/scratchpad/mut1050/test_sonda1050.py

## §5 DELTA TEST DEL MOTORE

- `gas.py` non toccato.
- `tests/test_unit_crm.py`: 1 test nuovo (`test_scrittore_regole_fisse`); suite CRM 242 passed (`242 passed in 58.01s`), rilanciata anche dal revisore (242 passed).
- Nessun FAIL.

## §6 STATO CI

Run del branch `claude/autonomia-dopo-521` alla scrittura (`gh api …/actions/runs?branch=claude/autonomia-dopo-521`):

```
50391188507 verifica-bot 85961195 completed skipped
50391146572 CI 85961195 in_progress null
```

Mappatura commit→run:
- 85961195 (head del push): run CI 50391146572, in corso alla scrittura dell'handoff; verifica-bot 50391188507 skipped (etichetta `verifica` non ancora messa).
- 5c92b39d: nessuna run su questo SHA (pushato insieme all'head; il suo albero è compreso in quello di 85961195).
- Commit di fine-task (questo handoff): run non ancora disponibile alla scrittura dell'handoff.

## §7 RISERVE APERTE

- R-1050-1 BASSA: con una regola «chi non contattare», a Opus non si dice cosa fare; un suo rifiuto passa il filtro e prende il posto della bozza (sempre da approvare). Correzione possibile: un segno fisso tradotto in «resta il testo di prima». Limite scritto in `reports/crm/guida.md`.
- R-1050-2 COSMETICA: righe vuote attorno al test nuovo; mutante del log con il testo dell'errore vivo ma irraggiungibile; «(tono, canali, cosa vendi)» ambiguo nella docstring. La guida è stata chiarita su cosa va a Opus.
- Non verificato: Opus vero con regole vere (precedenza, «tu» contro un eventuale «lei»).

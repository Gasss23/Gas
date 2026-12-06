# HANDOFF — Dossier di fine sessione

**Sessione:** 6 dicembre 2026, regola dei comandi copiabili e pulizia dei «16 caratteri» (ramo `claude/nifty-galileo-3k7kbm`, ripartito da main `51c9828f` dopo il merge della PR #437)

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #441 (https://github.com/Gasss23/Gas/pull/441): il check del bot è `neutral` (la PR tocca CLAUDE.md e `.claude/settings.json`), quindi decide l'operatore («mergia»).

## §1 SCOPE & ESITO FETTE

- **Fetta 1 — Comandi in blocchi copiabili**: FATTA. CLAUDE.md §3, «Stile verso l'operatore», punto (5): ogni comando da lanciare va in un blocco di codice a sé, uno per passo. Richiesta dell'operatore del 6-12. Notizia in `reports/bacheca.md`.
- **Fetta 2 — Promemoria post-compact**: FATTA. `.claude/settings.json`: il promemoria che riparte dopo la compattazione del contesto cita il punto (5) (V-1 del bot sulla #441). Review #923-CRM APPROVATO.
- **Fetta 3 — Pulizia dei «16 caratteri»**: FATTA. `modules/crm/__main__.py` usa `server.TOKEN_MIN` nel messaggio senza token, con un test nuovo; decisione 22 e `reports/report_notte.md` rimandano alla decisione 23 (V-2 del bot sulla #437). Review #922-CRM APPROVATO.
- **Fetta 4 — Stato e report**: FATTA. In `reports/stato_progetto.md` la PR #437 è segnata come mergiata (51c9828f) e c'è lo stato del Mac. V-2 del bot sulla #441 chiusa: §0 e `ultimo_report.md` ora usano la stessa frase.

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |   2 ++
 .claude/settings.json              |   2 +-
 CLAUDE.md                          |   2 +-
 modules/crm/__main__.py            |   2 +-
 reports/bacheca.md                 |   1 +
 reports/crm/decisioni.md           |   2 +-
 reports/diff_sessione.md           |  20 +++++++++++++-------
 reports/handoff.md                 | n/d
 reports/report_notte.md            |   2 +-
 reports/stato_progetto.md          |   3 ++-
 reports/ultimo_report.md           |  35 +++++++++++++++--------------------
 tests/test_unit_crm.py             |  11 +++++++++++
```

NB: la riga di `reports/handoff.md` dice `n/d` e manca la riga di totale (regola «n/d»): il conteggio dell'handoff non si può misurare mentre lo si scrive.

## §3 GIT LOG --ONELINE (sessione)

```
50488e25 chore(promemoria): la regola dei comandi copiabili nel promemoria post-compact
40117802 chore(revisore): memoria review #923 — APPROVATO
62031674 fix(crm): il messaggio senza token dice il minimo vero (TOKEN_MIN)
4683d0d9 chore(revisore): memoria review #922 — APPROVATO
e2ba1e56 docs(fine-task): report della regola dei comandi copiabili
8d421fb4 docs(stile): comandi da lanciare sempre in un blocco copiabile
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

Due review sul diff staged, prima di ciascun commit: #922-CRM per `62031674` (CRM e test), #923-CRM per `50488e25` (`.claude/settings.json`). I commit `8d421fb4` e `e2ba1e56` sono solo documenti fuori dal perimetro: lì il revisore non serviva. Verdetti integrali:

### Review #922-CRM

## VERDETTO: APPROVATO

Review #922-CRM. Diff staged su claude/nifty-galileo-3k7kbm sopra e2ba1e56: 4 file, +14/−3. Lo sha256 del diff staged è 584400ac0cb90df1d0c34d2fde12cfbbc177482caedf6f9b227f90ce3f11438c, uguale a quello dichiarato e identico anche dopo il commit della mia memoria, quindi l'indice non è stato toccato. Il working tree non ha modifiche fuori dallo staged. Ho letto prima CLAUDE.md (sezione 5), reports/stato_progetto.md (parti sul CRM) e la mia memoria, dove ci sono #919, #920 e #921-CRM e la lezione del 2026-10-09 sul valore diverso dal default.

Elementi del diff che ho esaminato:

1. `modules/crm/__main__.py:106` — il messaggio STOP di `cmd_serve` senza token ora stampa `{server.TOKEN_MIN}` invece del 12 scritto a mano.
   - Rischio esaminato: che il numero mostrato non coincida con la soglia vera.
   - `server` è lo stesso modulo che `token_da_env` legge a ogni chiamata (`modules/crm/server.py:1036`, confronto `len(t) >= TOKEN_MIN`), quindi messaggio e controllo usano la stessa costante.
   - La riga è lunga 108 caratteri, come altre 8 righe già presenti nel file; nel repo non c'è un limite configurato.
   - Il ramo resta fail-safe: stampa e `return 1`, nessuna eccezione.
   - Esito: ok.

2. `tests/test_unit_crm.py:991` — nuovo test `test_serve_senza_token_dice_il_minimo_vero`: `TOKEN_MIN` messo a 7 (`tests/test_unit_crm.py:996`), `_store` finto, token di 5 caratteri, controlla che esca con 1 e che lo stdout contenga «almeno 7 caratteri» (`tests/test_unit_crm.py:999`).
   - Rischio esaminato: un test che passa anche col numero scritto a mano. Con un valore diverso da quello reale (7 invece di 12) questo non può succedere.
   - `_store` è patchato sul modulo e `cmd_serve` lo cerca per nome a ogni chiamata, quindi la patch ha effetto. `monkeypatch` rimette tutto a posto alla fine.
   - Type hints presenti. Non è una simulazione di output dei tool: è un test unitario della riga di comando.
   - Prova di mutazione, fatta da me su una copia dell'indice: i 4 mutanti sono tutti uccisi.
     - «12» scritto a mano
     - `len(token)` al posto della costante
     - `return 0` al posto di `return 1`
     - messaggio stampato su stderr invece che su stdout
   - Esito: ok.

3. `reports/crm/decisioni.md:55` e `reports/report_notte.md:10` — aggiunto il rimando alla decisione 23 accanto ai vecchi «16 caratteri».
   - Rischio esaminato: riscrivere la storia delle decisioni. Non succede: il 16 originale resta e si aggiunge solo il rimando.
   - La decisione 23 esiste ed è datata 3 dicembre (`reports/crm/decisioni.md:57`).
   - Un `git grep` sull'indice di reports/, modules/ e scripts/ (esclusi lo storico e l'handoff) non trova altre frasi «16 caratteri» senza rimando.
   - Esito: ok.

4. Contesto, file non toccato: `scripts/crm/installa.sh:62` ha ancora «almeno 12 caratteri» scritto a mano.
   - La scelta è dichiarata e la correzione chiesta dal bot nel V-2 della #437 riguardava solo `__main__.py`, quindi non è una riserva.
   - Nota: nessun test lega quel numero a `TOKEN_MIN`. Se un giorno la soglia cambia, il messaggio di `installa.sh` resterà indietro senza che nessun test fallisca.
   - Rimedio economico, se mai servisse: un test che controlli `f"almeno {server.TOKEN_MIN} caratteri"` dentro `installa.sh`.
   - La cosmetica del #921-CRM («12 a mano») è quindi chiusa per `__main__.py` e resta aperta, per scelta, per `installa.sh`.
   - Esito: ok, nessuna azione richiesta.

Coerenza col progetto:
- Kernel, `_get_window`, tetto delle 10 iterazioni, tetto degli 8k in uscita e guardrail della memoria non sono toccati.
- Nessuno slicing della history e nessuna simulazione dei tool.
- La modifica rispetta l'idea «zero crash»: il messaggio di errore resta, è solo più preciso.
- Suite CRM sull'indice: 227 passed (226 prima, più il test nuovo).

Cosa NON ho verificato:
- `installa.sh` e `cmd_serve` sul Mac vero: il Mac non è collegato a questa sessione.
- La suite completa del motore: ho fatto girare solo `tests/test_unit_crm.py`. È l'unico test toccato e `__main__.py` è usato solo dal CRM, quindi non mi aspetto effetti altrove.
- Il commit di sola documentazione già sul ramo (regola dei comandi copiabili in CLAUDE.md, PR #441): escluso come mi hai chiesto.
- Lo stato della CI e del bot su questo diff: il diff non è ancora committato.

Memoria del revisore:
- Ho aggiunto la riga contatore `#922-CRM — 2026-12-06 — APPROVATO — …` in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md`.
- L'ho committata con `scripts/commit_memoria_revisore.sh` nel commit 4683d0d9, che contiene solo quel file.
- Nessuna lezione nuova: vale già quella del 2026-10-09 sul test fatto con un valore diverso dal default.

File rilevanti:
- /home/user/Gas/modules/crm/__main__.py
- /home/user/Gas/tests/test_unit_crm.py
- /home/user/Gas/reports/crm/decisioni.md
- /home/user/Gas/reports/report_notte.md
- /home/user/Gas/scripts/crm/installa.sh (contesto, non nel diff)
- /home/user/Gas/.claude/agents/memoria_revisore.md

### Review #923-CRM

## VERDETTO: APPROVATO

Review #923-CRM: V-1 (COSMETICA) del bot sulla PR #441, diff staged sul ramo claude/nifty-galileo-3k7kbm sopra 62031674. Un file, +1/−1. Lo sha-256 del diff staged è 340f023283b0884242dfad6fa8174ecc6c39fb8c66f636b1f1af9bdb905e680c, uguale a quello che mi hai dato, e non è cambiato dopo il commit della memoria.

Letture fatte: CLAUDE.md (sez. 1, 5, 8, 10 e §3), reports/stato_progetto.md (testa e voce «Comandi in blocchi copiabili»), .claude/agents/memoria_revisore.md (coda e lezioni su settings.json e post-compact, #278 e #281).

**Elementi del diff esaminati**

- `.claude/settings.json:13` — Promemoria SessionStart post-compact. Dopo «RISPOSTE BREVI SEMPRE.» aggiunge «COMANDI DA LANCIARE: sempre in un blocco di codice a sé, uno per passo (CLAUDE.md §3 punto 5).».
  - Rischio esaminato: echo rotto, testo alterato altrove, caratteri invisibili.
  - Prova 1: ho fatto la sostituzione di stringa sulla riga vecchia. L'inserzione è l'unica modifica.
  - Prova 2: nel comando ci sono 2 apici singoli, cioè solo quelli che aprono e chiudono l'echo.
  - Prova 3: ho estratto il comando dal JSON e l'ho eseguito sia con bash sia con sh. Esito: rc 0, stderr vuoto, testo intero, output identico nelle due shell.
  - Prova 4: non ci sono caratteri Cf o Cc. Gli unici caratteri non ASCII sono «—», «§» ed «é», e «—» c'era già. `git diff --cached --check` è pulito.
  - Esito: ok.
- `.claude/settings.json:9` — Struttura dell'hook (matcher «compact») e degli altri hook: PreToolUse con review_gate.sh, SessionEnd, Stop.
  - Rischio esaminato: indebolire il gate o gli altri hook.
  - Il diff tocca solo la riga 13. Il JSON si carica sia a HEAD sia nello staged. Nessun test, script o workflow legge il testo del promemoria: ho cercato «REGOLE CRITICHE», «post-compact» e «SessionStart» in .py, .sh e .yml e non c'è nessun risultato.
  - Esito: ok.
- `CLAUDE.md:17` (contesto) — Punto (5) di «Stile verso l'operatore».
  - Rischio esaminato: un rimando sbagliato o che si può leggere in due modi, e il promemoria che dice cose diverse dalla fonte.
  - In tutto CLAUDE.md c'è un solo «(5)», sulla riga 17, dentro §3. Il promemoria riassume bene il punto: blocco a sé, un blocco per passo. Lascia fuori solo «mai tra backtick singoli», che si trova seguendo il rimando.
  - Esito: ok.
- `.claude/commands/fine-task.md:308` (contesto) — §5 «In chat: solo il riepilogo breve».
  - Il bot l'aveva citato nella V-1 come secondo posto che non nomina il punto (5). La correzione che il bot proponeva riguardava però solo il promemoria, e qui il §5 rimanda al riepilogo di CLAUDE.md, quindi il punto (5) vale anche lì per rinvio.
  - Esito: ok. Resta solo una nota fuori dal diff, non una riserva.

Ho anche controllato la coerenza col progetto. La modifica riguarda solo il processo e lo stile verso l'operatore. Non tocca il motore, `_get_window`, il tetto di 10 iterazioni né il tetto di 8k. Non c'è slicing della history e non si simula l'output di nessun tool. Il testo della V-1 l'ho letto dalla review del bot sulla PR #441 (head e2ba1e56) e la modifica corrisponde alla correzione proposta.

**Rischio escluso**

- Non ho verificato che Claude Code esegua davvero l'hook SessionStart con matcher «compact» e ne inietti l'output dopo una compattazione vera: in questa sessione di review non posso provocare una compattazione. Ho provato solo che il comando, eseguito a mano, stampa il testo giusto.
- Non ho rifatto la suite unit: il diff non tocca codice e nessun test legge questo testo.

**Memoria**

Ho aggiunto in coda a /home/user/Gas/.claude/agents/memoria_revisore.md la riga contatore #923-CRM (APPROVATO, nessuna lezione nuova). L'ho committata con scripts/commit_memoria_revisore.sh nel commit 40117802 («chore(revisore): memoria review #923 — APPROVATO»), che ora è HEAD del ramo. L'indice è rimasto intatto: c'è ancora staged solo .claude/settings.json e lo sha-256 è sempre 340f0232…. Ora puoi creare il marcatore con `bash scripts/segna_review_ok.sh` e fare il commit.

## §5 DELTA TEST DEL MOTORE

- `tests/test_unit_crm.py`: **227 passed** (prima 226: +1 test, `test_serve_senza_token_dice_il_minimo_vero`).
- Prova di mutazione: col messaggio di prima, quello con il 12 scritto a mano, il test nuovo fallisce. Il revisore #922-CRM ha ucciso 4 mutanti su 4.
- Kernel (`gas.py`) non toccato.

## §6 STATO CI

```
completed	success	Regola: comandi da lanciare sempre in un blocco copiabile	verifica-bot	claude/nifty-galileo-3k7kbm	pull_request_target	47710181727	2m14s	2026-12-06T22:27:13Z
completed	skipped	Regola: comandi da lanciare sempre in un blocco copiabile	verifica-bot	claude/nifty-galileo-3k7kbm	pull_request_target	47710175315	7s	2026-12-06T22:27:10Z
in_progress		docs(fine-task): report della regola dei comandi copiabili	CI	claude/nifty-galileo-3k7kbm	push	47710172968	9m24s	2026-12-06T22:27:09Z
```

- `8d421fb4`: run CI 47710104033 (push), in corso al primo handoff.
- `e2ba1e56`: run CI 47710172968 sulla PR #441. Il bot l'ha trovata in corso alla verifica; `handoff-check` era success.
- `62031674`, `40117802`, `50488e25` e il commit di fine-task: run non ancora disponibile alla scrittura dell'handoff. Vengono pushati insieme, quindi la run del push proverà solo l'albero del commit di testa.

## §7 RISERVE APERTE

- Nota del revisore #922-CRM, non riserva: `scripts/crm/installa.sh` ha ancora il «12» scritto a mano. Nessun test lo lega a `TOKEN_MIN`: se la soglia cambia, il messaggio resta indietro.
- Nota del revisore #923-CRM: non è provato che l'hook SessionStart «compact» inietti davvero il testo dopo una compattazione vera. È provato solo il comando, lanciato a mano.
- Copia cifrata del CRM ancora SPENTA sul Mac (manca `GAS_CRM_BACKUP_PASSWORD`): l'operatore la sta accendendo.
- Restano le riserve delle PR precedenti in `reports/stato_progetto.md`.

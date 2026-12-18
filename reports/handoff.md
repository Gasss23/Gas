# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-18 — segno «non contattare» a sole lettere (fetta minima chiesta da M1 dopo la #523; sotto-chat di M1)

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #525 (https://github.com/Gasss23/Gas/pull/525) secondo CLAUDE.md §10 (la mergia M1).
2. Dopo il merge, sul Mac: `git pull` in `~/Gas` e riavvio del CRM (`com.gas.crm`).

---

## §1 SCOPE & ESITO FETTE

- **Fetta 1 — segno sulla forma a sole lettere, prima e dopo `pulisci`** (bot #523 V-1, R-1051-1): `FATTA`.
- **Fetta 2 — commento sopra `INTESTAZIONE_REGOLE` e riga vuota** (parte di R-1051-2): `FATTA`.
- **«decisione di M1» nella docstring** (resto di R-1051-2): `DEFERITA — cosmetica, nello stato`.

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |   2 ++
 modules/crm/scrittore.py           |  29 ++++++++++++++++++++++++-----
 reports/diff_sessione.md           |  13 ++++++-------
 reports/handoff.md                 | n/d
 reports/stato_progetto.md          |   1 +
 reports/ultimo_report.md           |  21 +++++++++------------
 tests/test_unit_crm.py             |  25 ++++++++++++++++++++++++-
```

NB: regola «n/d» — il conteggio di `reports/handoff.md` non è misurabile al momento della scrittura; riga di totale tolta.

## §3 GIT LOG --ONELINE (sessione)

```
5b673db7 crm: segno «non contattare» cercato sulla forma a sole lettere
4a0f42dc chore(revisore): memoria review #1054 — APPROVATO CON RISERVE
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

Commit 5b673db7 — review #1054 (verdetto integrale):

## VERDETTO: APPROVATO CON RISERVE

Review #1054. Diff staged su `claude/crm-segno-lettere` (base f61d1ff5): 2 file, +48/−6. Lo sha256 del diff è 8dbdef5e, identico prima e dopo la review, e per i due file il worktree coincide con l'indice. Ho letto prima CLAUDE.md (sez. 5, 8, 9, 10), `reports/stato_progetto.md` (PR aperte e riserve) e la mia memoria.

**Cosa ho rifatto io**
- Ho esportato l'indice nello scratchpad e rilanciato la suite CRM: 244 passed.
- Ho provato 10 mutanti sul codice esportato: 9 uccisi, 1 vivo (dettaglio sotto).
- Ho sondato i falsi positivi e i motivi d'errore.

**Elementi del diff esaminati**
1. `modules/crm/scrittore.py:213` — `ha_segno_non_contattare` cerca `_SEGNO_LETTERE` nella forma a sole lettere di `_forme_confronto`. Rischi esaminati: falsi positivi, forme del segno, casefold. Esito: ok. I 9 testi standard di `messaggi._TESTI`, completi di riga STOP e nota, non scattano. Non scattano nemmeno «non esitare a contattarmi», «non essere contattato», «non contattarti», «nonché contattare», «non ti contattare». Scattano «Ciao Shannon, contattare…», «non contattare l'assistenza», «Vernon\nContattare», «anon contattare»: è il prezzo dichiarato nella docstring. Non vengono visti, e non serve: «N0N_», la O cirillica, «CONTATARE», «NON 1 CONTATTARE».
2. `modules/crm/scrittore.py:317` — primo controllo, sul testo grezzo. Rischio esaminato: è ridondante? Esito: riserva cosmetica. Il mutante che lo toglie sopravvive su tutti i 259 test CRM, perché `pulisci` toglie solo caratteri, mai lettere del segno, e il secondo controllo prende tutto. Il primo controllo conta solo per il motivo mostrato. Sondato: con «NON_CONTATTARE: … non perdere tempo» il motivo diventerebbe «contiene «perder»»; con il segno più 900 caratteri diventerebbe «troppo lungo». L'esito non cambia: resta il testo di prima.
3. `modules/crm/scrittore.py:320` — secondo controllo, sul testo pulito. Rischio esaminato: si raggiunge davvero? Esito: ok. È raggiungibile solo col caso `"NON_" + RIGA_STOP + "CONTATTARE"`: il primo controllo non lo vede, `pulisci` ricompone il segno, il secondo lo ferma. Le altre 10 forme le prende già il primo. Il mutante che toglie il secondo controllo è ucciso proprio da questo caso.
4. `tests/test_unit_crm.py:2376` — il caso della riga STOP dentro `test_scrittore_non_contattare`. Esito: ok. È l'unico caso che uccide «secondo controllo tolto», «secondo controllo sul grezzo» e «secondo controllo prima di pulisci».
5. `tests/test_unit_crm.py:2390` — test unitario di `ha_segno_non_contattare`. Esito: ok. Il negativo «non contattarmi» blocca un segno accorciato a «noncontatta»; i positivi coprono zero-width, carattere di controllo, larghezza piena, accenti e trattini. Ho anche verificato che prima del test nuovo e prima di `test_tetto_degli_eventi_atomico` ci siano due righe vuote (E302 chiuso) e che nessuna riga aggiunta superi i 99 caratteri.
6. `modules/crm/scrittore.py:99` — commento R6 spostato sopra `INTESTAZIONE_REGOLE`. Esito: ok. Ora è coerente con la precedenza sul tono.

Citazione di contesto: `modules/crm/messaggi.py:25` (`RIGA_STOP`, il testo che `_senza_coda` toglie dal mezzo).

**Mutanti**
- Uccisi (9): secondo controllo tolto; `[0]` al posto di `[1]`; segno senza casefold (diventa la stringa vuota, quindi scatta sempre); secondo controllo sul grezzo; riga di prima (vecchio controllo, senza il secondo); senza NFKC; segno col trattino basso; secondo controllo prima di `pulisci`; ricerca sulla forma con gli spazi.
- Vivo (1): primo controllo tolto. È quasi equivalente: cambia solo il motivo (punto 2).

**Riserve**
- R-1054-1 COSMETICA: nei falsi positivi l'operatore legge «le regole fisse dicono di non scrivere a questo cliente», che è falso. Vale anche senza regole scritte: prima, col segno esatto, il caso era quasi impossibile. Inoltre manca un test «segno + parola vietata» che uccida il mutante del primo controllo.
- R-1054-2 COSMETICA: la docstring del test unitario attribuisce il caso `\x07` al controllo dopo `pulisci`, ma in `riscrivi` quel caso lo ferma già il primo controllo.
- R-1051-2 è chiusa solo in parte (E302 e commento). Resta «decisione di M1» nella docstring del modulo, non toccata: nello stato non va segnata come chiusa del tutto.

Coerenza col progetto: nessuno slicing della storia, nessuna simulazione di tool (`_ClaudeFinto` è il doppio di test già esistente). La funzione è pura e non solleva eccezioni: `testo or ""` dentro `_forme_confronto`, `str(grezzo or "")` nel chiamante. Nel dubbio la riscrittura si ferma e resta il testo di prima, cioè va dal lato sicuro. Nessun guardrail del kernel toccato.

**Non verificato**: come risponde davvero Opus con regole vere, cioè se usa il segno o una frase di rifiuto, che passerebbe (limite dichiarato). Non si riproduce senza `claude -p` e l'abbonamento. Non ho controllato nemmeno la versione Unicode di NFKC sul Mac e sul VPS: per le forme provate qui non conta.

Memoria: riga #1054 e una lezione committate con `scripts/commit_memoria_revisore.sh` (4a0f42dc, solo `.claude/agents/memoria_revisore.md`). Il diff staged non è committato ed è intatto (sha256 8dbdef5e). Nella memoria di questo ramo non ci sono le righe #1052 e #1053: ho usato il numero #1054 che mi hai dato.

File:
- /home/user/Gas/modules/crm/scrittore.py
- /home/user/Gas/tests/test_unit_crm.py
- /home/user/Gas/.claude/agents/memoria_revisore.md
- Script dei mutanti e delle sonde: /tmp/claude-0/s/503663808920/scratchpad/rev1054_tools/mutanti.py, /tmp/claude-0/s/503663808920/scratchpad/rev1054_tools/sonde.py

## §5 DELTA TEST DEL MOTORE

- `gas.py` non toccato.
- `tests/test_unit_crm.py`: 1 test nuovo (`test_segno_non_contattare_forma_a_sole_lettere`) e 7 forme nuove in `test_scrittore_non_contattare`; suite CRM 243 → 244 passed (`244 passed in 58.07s`), rilanciata anche dal revisore (244 passed).
- Nessun FAIL.

## §6 STATO CI

Run del branch `claude/crm-segno-lettere` alla scrittura (`gh api …/actions/runs?branch=claude/crm-segno-lettere`):

```
50398118530 verifica-bot 5b673db7 completed skipped
50398112283 CI 5b673db7 in_progress null
```

Mappatura commit→run:
- 5b673db7 (head del push): run CI 50398112283, in corso alla scrittura dell'handoff; verifica-bot 50398118530 skipped (etichetta `verifica` non ancora messa).
- 4a0f42dc: nessuna run su questo SHA (pushato insieme all'head; il suo albero è compreso in quello di 5b673db7).
- Commit di fine-task (questo handoff): run non ancora disponibile alla scrittura dell'handoff.

## §7 RISERVE APERTE

- R-1054-1 COSMETICA: in un falso positivo l'operatore legge «le regole fisse dicono di non scrivere a questo cliente», che è falso; manca un test «segno + parola vietata» per il primo controllo (mutante vivo: cambia solo il motivo).
- R-1054-2 COSMETICA: la docstring del test attribuisce il caso del carattere di controllo al secondo controllo.
- Resto di R-1051-2: «decisione di M1» nella docstring del modulo.
- Ancora aperti dalla #523: bot V-2 COSMETICA (la guida dà il tono per deciso), verifica esterna V-2 BASSA (una frase di rifiuto senza segno passa: limite dichiarato).

# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-18 — Il messaggio di un non operatore contamina la finestra anche nei turni dopo (riserva 1 di M1 sulla #494); CR isolato rifiutato nelle note

Sotto-chat di M1, dopo il merge della #494 (255c177e, con #490 e #491). Ramo `claude/finestra-non-operatore`, nato dalla testa della #494 e riallineato a main 255c177e (nessuna modifica di contenuto). Fetta di sicurezza (cancello e firma): secondo passaggio di M1.

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR di questa fetta (numero e link nella descrizione della PR e nel messaggio a M1) dopo CI, bot, verifica esterna e secondo passaggio di M1.
2. R-1017-1, deciso da M1 il 18-12: il lead salvato da un messaggio inoltrato, di un altro membro o modificato resta «non fidato» (niente eccezione); la conferma anche da Telegram coi bottoni e la firma è la prossima fetta.

## §1 SCOPE & ESITO FETTE

- **Riserva 1 del secondo passaggio di M1 sulla #494** (un messaggio di un non operatore arrivato in un turno prima resta nella finestra, e un «ok» dell'operatore poteva far partire `in_sottofondo` senza firma): `FATTA`. `run_turn(mittente_operatore: Optional[bool] = None)`; un False esplicito (il bot per un altro membro, un inoltro o un messaggio modificato) segna il messaggio nella storia (`CHIAVE_NON_OPERATORE`), che contamina la finestra finché c'è: `in_sottofondo` e le azioni incerte vanno alla firma anche nei turni dopo. Il segno non va ai provider, rende «INPUT ESTERNO» il riepilogo di compressione e non fidata la riflessione. None (chiamanti che non lo dicono: notte, sottofondo, turno effimero) non segna. Chiude anche la V-2 del bot #494 su d2e0d539.
- **Verifica esterna #494 V-1 / bot #494 V-1** (CR da solo nelle note della rubrica): `FATTA`, ammesso solo prima di un a capo.
- **Bot #494 V-3 / verifica esterna #494 V-2** (fonte della delega per la decisione 12): `FATTA`, testo di M1 nello stato (decisione 12).
- **Conferma da Telegram dei lead non fidati coi bottoni** (richiesta di M1 su R-1017-1): `DEFERITA — prossima fetta, nello stato`.
- **Falso rosso di `scripts/bot_esito.py`** (richiesta di M1): `DEFERITA — fetta a parte, macchina del bot`.

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |    5 ++
 gas.py                             |   57 +++++++++++++----
 modules/telegram/bot.py            |    7 +-
 reports/bacheca.md                 |    1 +
 reports/diff_sessione.md           |   20 ++----
 reports/handoff.md                 | n/d
 reports/stato_progetto.md          |   15 +++--
 reports/ultimo_report.md           |   28 ++++----
 tests/test_unit_kernel.py          |   65 +++++++++++++++++++
```

NB: regola «n/d»: il conteggio di `reports/handoff.md` non è misurabile mentre lo si scrive, e la riga di totale è tolta. Base: `git merge-base origin/main HEAD` = 255c177e.

## §3 GIT LOG --ONELINE (sessione)

```
5e00087b Merge origin/main (255c177e, #494 mergiata) in claude/finestra-non-operatore
dbbc98aa chore(revisore): memoria review #1018 — APPROVATO CON RISERVE
d9ed3b74 feat(cancello): il messaggio di un non operatore contamina la finestra anche nei turni dopo (riserva 1 di M1 sulla #494); CR isolato rifiutato nelle note
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

### Review #1017 (primo giro sul diff del commit d9ed3b74, prima delle correzioni)

## VERDETTO: APPROVATO CON RISERVE

Review #1017. Diff staged su `claude/finestra-non-operatore` (base d2e0d539), 2 file, +84/−9, sha256 del diff e3acd70f (lo stesso prima e dopo la review). Ho letto CLAUDE.md (sezioni 5, 8 e 9), lo stato (righe 1-12, 80-92, la riga 110 decisione 12 e la riga 117) e le lezioni della memoria su segni, contaminazione e test vacui.

**Elementi del diff esaminati**
- `gas.py:6526`: segna il messaggio dell'utente (`history[-1]`) solo con False esplicito e in un turno dell'operatore. Ho cercato modi in cui il segno si perde. `_add_to_history` (gas.py:2659) non salva, quindi tra l'aggiunta e il segno non c'è nessuna scrittura e l'hash di base dell'unione resta coerente. La mia sonda conferma: il segno è su disco, sopravvive alla ricarica in un kernel nuovo (la finestra resta contaminata, `in_sottofondo` va alla firma) e sopravvive all'unione tra due processi (bot, poi terminale). Esito: ok.
- `gas.py:2942`: `_finestra_e_contaminata` ora vede anche il nuovo segno. Ho controllato la compressione: `gas.py:2420` usa la stessa funzione, quindi il riepilogo esce marcato INPUT ESTERNO, nella storia compressa non resta nessun segno e la finestra col solo riepilogo è contaminata (sonda). `_get_window` e `_cap_window_chars` restituiscono gli stessi dict (`gas.py:2727`). Il segno esce dalla finestra come ogni altra contaminazione, e insieme a lui sparisce anche il testo. La risposta del turno A non può restare senza il suo messaggio user, perché la finestra parte sempre da un user. Esito: ok.
- `gas.py:1576`: `_senza_segni_interni` toglie tutte e due le chiavi. Il payload si costruisce in un solo punto, `gas.py:6699`, che vale per tutti i provider della cascata. Nella sonda, con un client OpenAI-compatibile finto (json.dumps dei messages), la chiave non arriva mai al gratuito. Riepilogo (gas.py:2459) e trascrizione della riflessione (gas.py:5154) sono testo, senza chiavi. Esito: ok.
- `gas.py:6454`: i tre stati. Con None, `_turno_dal_operatore` resta `is True`, cioè False come col vecchio default, e non mette nessun segno (sonda P7). Solo un False esplicito segna. Esito: ok, None non apre varchi.
- `gas.py:5299`: la riflessione su tutta la storia. Esito: riserva, il mutante resta VIVO (vedi R-1017-2).
- `gas.py:5875`: un `\r` non seguito da `\n` è rifiutato. Lo slicing `testo[i+1:i+2]` non va in IndexError in fondo alla stringa. `\r\r\n` è rifiutato (il primo `\r`), il CRLF passa. Il mutante che toglie la clausola è ucciso da T128h (`tests/test_unit_kernel.py:16720`). Esito: ok.
- `tests/test_unit_kernel.py:13280` (T105g5): uccide i mutanti «segno tolto» e «contaminata senza segno». Esito: ok.
- `tests/test_unit_kernel.py:13295` (T105g6): la parte sullo stdin è vacua (vedi R-1017-3). La chiamata diretta a `_senza_segni_interni` invece uccide il mutante «tupla senza la chiave nuova». Esito: riserva cosmetica.

**Contesto verificato a HEAD (file non toccati)**
- `modules/telegram/bot.py:1177` forza sempre un bool. `modules/telegram/bot.py:1064` dà False per gli altri membri, gli inoltri e i messaggi modificati.
- Gli unici altri chiamanti di `run_turn`: server voce e terminale passano True; sottofondo, notte e il turno effimero non lo passano, quindi None, nessun segno.
- `brains/claude_cli.py:155` (`_trascrizione`) legge solo role, content, tool_calls, tool_call_id e name.

**Mutanti** (suite kernel completa su un indice esportato)
- 4 uccisi: segno tolto (T105g5), contaminata senza il segno (T105g5 e T105g6), tupla senza la chiave (T105g6), clausola `\r` tolta (T128h).
- 1 vivo: la riflessione senza `_ha_non_operatore(self.history)`, 1418/0.
- 2 equivalenti, sono cinture:
  - la guardia `self._turno_sottofondo and` a `gas.py:6526`: nessun chiamante passa False nei turni effimeri, di notte o in sottofondo;
  - l'azzeramento nel finally a `gas.py:7052`: il valore si riassegna a ogni turno (`gas.py:6454`) e si legge solo dopo.
- Suite intatta: 1418 PASS, 0 FAIL, rieseguita da me.

**Riserve**
- **R-1017-1 BASSA**, effetti non dichiarati, provati con una sonda su HEAD e sul diff. Il segno contamina tutte le decisioni del cancello, non solo `in_sottofondo`:
  - (a) un lead salvato da un messaggio inoltro, di un altro membro o modificato diventa «non fidato» nel DB in modo persistente (`gas.py:4127`), con avviso. Sonda: su HEAD d2e0d539 `non_fidato=0`, col diff `=1`. Resta così anche dopo /clear, finché l'operatore non lo conferma dal terminale. Probabilmente è il flusso CRM normale («inoltro il messaggio del cliente, salvalo»);
  - (b) un messaggio modificato dall'operatore stesso contamina finché resta nella finestra (falso positivo, lato sicuro);
  - (c) il processo in sottofondo ricarica la storia condivisa (`gas.py:6013`) e se ha in finestra un messaggio segnato manda alla firma le sue azioni incerte;
  - (d) la riflessione resta non fidata fino a /clear.
  Tutto va verso il lato sicuro ed è coerente col rischio di iniezione da testo di terzi, ma va scritto nello stato e nell'handoff. Il punto (a) va detto all'operatore, perché cambia l'uso del CRM.
- **R-1017-2 BASSA**: manca un test della riflessione con un messaggio segnato fuori dalla finestra ma ancora nella storia (`esito["contaminata"]` deve essere True). Oggi il mutante è vivo.
- **R-1017-3 COSMETICA**: in `tests/test_unit_kernel.py:13295` la parte sullo stdin non prova niente: lo stdin del forte non porterebbe la chiave nemmeno senza la pulizia. Va sostituita con un finto OpenAI-compatibile come in T103h, oppure va tolta la frase «non arriva al modello» dal nome del test.
- **R-1017-4 COSMETICA**, docstring superate:
  - `_senza_segni_interni`: dice «la chiave del seguito»;
  - `_finestra_e_contaminata`: non nomina il nuovo segno;
  - `_campo_contatto_rifiutato`: dice «note ammettono ritorno a capo»;
  - `_risposta_del_turno` nel bot: dice «False per prudenza», ma ora False segna anche il messaggio.

**Risposte alle domande**
1. Il segno non si perde: salvataggio e ricarica, unione tra processi, compressione e finestra sono tutti provati. Ai provider non arriva, né ai gratuiti né nel riepilogo.
2. Solo forte (`gas.py:6535`) e riflessione rimandata (`gas.py:5281`) proteggono la privacy del parlato della stanza: è la scelta A dell'operatore. Qui il rischio è l'iniezione, e la contaminazione è la leva giusta. Con `GAS_SOLO_OPUS` acceso (default) va comunque tutto a Opus. Con `GAS_SOLO_OPUS=0` un inoltro col nome di un cliente va ai gratuiti come il testo scritto dall'operatore: è un comportamento di prima e vale per tutto il testo, non è di questo diff.
3. None non apre varchi rispetto a prima.
4. Al bot non serve altro, passa sempre True o False.

**Rischi esclusi (non verificati)**
- Non ho provato con Telegram vero né con le forme reali degli update modificati o inoltrati, e non ho provato con `claude -p` o Groq veri: in sviluppo non si riproducono.
- Le suite telegram, notte, sottofondo e gate non le ho rieseguite: mi fido delle 1605 passate dichiarate.
- Non ho provato le scritture davvero concorrenti tra bot e server voce, solo l'unione in sequenza.
- Il testo esatto della riserva (1) del secondo passaggio di M1 non l'ho trovato nel repo: ho giudicato sulla descrizione del chiamante.
- È una fetta di sicurezza: serve il secondo passaggio prima del merge autonomo esteso.

**Memoria**
- In /home/user/Gas/.claude/agents/memoria_revisore.md ho aggiunto in coda la riga #1017 e 2 lezioni: lo stdin del forte non prova l'assenza di chiavi; un segno nuovo eredita tutti gli effetti di `_finestra_e_contaminata`.
- La memoria NON è in staging e NON ho lanciato `scripts/commit_memoria_revisore.sh`, come mi hai chiesto: la committi tu.
- La sonda è in /tmp/claude-0/s/503663808920/scratchpad/probe/sonda1017.py.

### Review #1018 (commit d9ed3b74, delta dopo #1017)

## VERDETTO: APPROVATO CON RISERVE

Review #1018: secondo giro, solo sulle differenze rispetto alla #1017. Ramo `claude/finestra-non-operatore` sopra d2e0d539. Il diff staged è di 3 file, +113/−16. Lo sha256 è 2ca62c0f, uguale a quello della copia in /tmp/claude-0/s/503663808920/staged1018.diff, ed è rimasto uguale dopo la mia riga di memoria. Letture obbligatorie fatte: CLAUDE.md (sezioni 5, 8, 9), reports/stato_progetto.md (intestazione e parti sulla #494) e le lezioni recenti in memoria (le due del 18-12 sulla #1017 comprese).

**Cosa cambia rispetto a e3acd70f.** L'ho confrontato con l'indice della #1017 esportato in /tmp/claude-0/s/503663808920/scratchpad/rev1017:
- gas.py cambia solo nelle docstring: l'albero del codice senza docstring è identico.
- bot.py rispetto a HEAD cambia solo in commenti e docstring: albero del codice senza docstring identico, quindi niente cambia nel comportamento.
- Nei test c'è T80v2 nuovo e T105g6 riscritto.

**Elementi del diff esaminati**
- `gas.py:5302` — la riflessione considera contaminata la storia se in cronologia c'è un messaggio di un non operatore (`_ha_non_operatore(self.history)`). Rischio: il mutante «clausola tolta» era vivo nella #1017. Ho rifatto il mutante sull'indice esportato: 1418 PASS, 1 FAIL, ucciso solo da T80v2. Il dettaglio del fallimento dice `contaminata: False`, `recap_tipo: 'recap'`. **ok**, R-1017-2 chiusa.
- `tests/test_unit_kernel.py:9515` — T80v2: il messaggio del non operatore è il più vecchio della cronologia, fuori dalla finestra di riflessione. Il controllo `_fuori80n` lo verifica e vale True nel log. Il testo non comincia col prefisso del riepilogo, quindi a contaminare è solo il segno. Rischio: test vacuo. **ok**.
- `tests/test_unit_kernel.py:13310` — T105g6 senza la parte sullo stdin del forte, ora col nome «si toglie prima dei provider». Rischio: nome più largo della prova. Il mutante «tupla `_SEGNI_INTERNI` senza la chiave» è ucciso da T105g6. Il mutante «payload senza `_senza_segni_interni`» su `gas.py:6702` è ucciso da T103h, il test del segno del seguito a voce (`tests/test_unit_kernel.py:12855`). Ho cercato con grep le chiamate ai provider: tutte quelle di run_turn usano il payload costruito a `gas.py:6702`; la riflessione manda una trascrizione in testo; la compressione non chiama nessun modello. Quindi l'affermazione regge. **ok**, R-1017-3 chiusa.
- `gas.py:1576`, `gas.py:2942`, `gas.py:5862` — docstring di `_senza_segni_interni` (tutte e due le chiavi), di `_finestra_e_contaminata` (nomina il segno nuovo) e di `_campo_contatto_rifiutato` (il ritorno a capo vale solo prima di un a capo, coerente con la clausola `\r`). Rischio: docstring che non corrispondono al codice. **ok**, R-1017-4 chiusa.
- `modules/telegram/bot.py:1157` e `modules/telegram/bot.py:1178` — solo docstring e commento. Il segno nella storia c'è solo nei turni che offrono in_sottofondo: per il kernel del bot, con turno normale e storia caricata, vuol dire sempre. **ok**.

**Test (sull'indice esportato, con HF_HUB_OFFLINE=1)**
- Suite del kernel: 1419 PASS, 0 FAIL.
- tests/test_unit_telegram_voce.py + tests/test_unit_notte.py: 466 passed.
- Mutanti: 3 eseguiti, 3 uccisi (riflessione, tupla, payload).

**Riserve**
1. R-1017-1 BASSA, ancora aperta: gli effetti a-d (lead «non fidato» da un inoltro, messaggio modificato dall'operatore, processo in sottofondo che ricarica la storia, riflessione non fidata fino a /clear). Nel reports/stato_progetto.md del working tree non c'è ancora (grep «R-1017-» = 0). Va scritta in stato e handoff prima del fine-task e portata a M1, come avete detto. Per CLAUDE.md la riserva va tracciata nello stato perché il commit sia consentito.

**Rischio escluso**
- Non ho rifatto le sonde a-d della #1017 (ricarica da disco, unione tra processi, flusso del CRM su HEAD e sul diff): il codice che le riguarda non è cambiato, l'albero senza docstring è identico. Non verificato neanche il comportamento col Telegram vero e col forte vero sul Mac: non si riproduce qui.

**Memoria**
- Ho aggiunto in coda a /home/user/Gas/.claude/agents/memoria_revisore.md la riga `#1018 — 2026-12-18 — APPROVATO CON RISERVE — …` e una lezione nuova: un test che prova solo l'helper di pulizia non prova che il payload ci passi, bisogna mutare il punto in cui si costruisce il payload.
- Il file non è in staging e non ho lanciato lo script di commit della memoria, come mi avete chiesto: la committate voi con le righe della #1017. Lo stato del working tree resta: memoria modificata, indice = 3 file, sha256 2ca62c0f.

Indice e mutanti esportati: /tmp/claude-0/s/503663808920/scratchpad/idx1018, /tmp/claude-0/s/503663808920/scratchpad/mut1018, /tmp/claude-0/s/503663808920/scratchpad/mut1018m2, /tmp/claude-0/s/503663808920/scratchpad/mut1018m3. Log: /tmp/claude-0/s/503663808920/scratchpad/k1018_idx.log, /tmp/claude-0/s/503663808920/scratchpad/k1018_mut.log, /tmp/claude-0/s/503663808920/scratchpad/k1018_m2.log, /tmp/claude-0/s/503663808920/scratchpad/k1018_m3.log, /tmp/claude-0/s/503663808920/scratchpad/tg1018.log.

## §5 DELTA TEST DEL MOTORE

`PYTHONPATH=. python3 tests/test_unit_kernel.py` con `HF_HUB_OFFLINE=1` (nel container il modello di embedding non si scarica: T30e in SKIP):

```
main 255c177e (#494 mergiata):       === RIEPILOGO: 1415 PASS, 0 FAIL ===
d9ed3b74 (questa fetta):             === RIEPILOGO: 1419 PASS, 0 FAIL ===
```

+4: T105g5, T105g6, T80v2, T128h. Un primo tentativo col default False segnava anche i turni del kernel dei test che modellano il terminale senza parametro (25 FAIL): da qui i tre stati di `mittente_operatore`. `pytest tests/test_unit_sottofondo.py tests/test_unit_telegram_voce.py tests/test_unit_notte.py tests/test_unit_gate.py`: 1605 passed (primo giro); telegram_voce + notte 466 passed dopo il delta. Nessun FAIL.

## §6 STATO CI

- `d9ed3b74`, `dbbc98aa`, `5e00087b`: nessuna run su questi SHA (pushati insieme al commit di fine-task).
- Commit di fine-task: run non ancora disponibile alla scrittura dell'handoff.

## §7 RISERVE APERTE

- R-1017-1 BASSA (effetti verso il lato sicuro, nello stato): (a) lead «non fidato» da un messaggio inoltrato, di un altro membro o modificato, anche dopo /clear, finché l'operatore non lo conferma (decisione di M1: resta così; conferma da Telegram nella prossima fetta); (b) un messaggio modificato dall'operatore contamina finché resta nella finestra; (c) il processo in sottofondo che ricarica la storia con un messaggio segnato manda alla firma le sue azioni incerte; (d) riflessione non fidata fino a /clear.
- Dalla #494: riserva (2) del secondo passaggio di M1 (figlio della prova che riparte da 0 col tetto a mezzanotte, bassa); limite dichiarato della decisione 12 (testo di terzi incollato dall'operatore nel suo messaggio).

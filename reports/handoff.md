# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-11-29/30 — R7 fetta 5: piano a passi scritto dal cervello forte per i compiti in sottofondo (sotto-chat di M1), PR #426; riallineata a main il 30-11 e il 2-12

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #426 (https://github.com/Gasss23/Gas/pull/426). Numero e URL presi dall'output di `gh api repos/Gasss23/Gas/pulls -X POST` (qui `gh pr` non c'è). L'operatore ha detto «mergia» (riferito da M1 il 30-11): mergia M1, non l'agente. Ramo riallineato a main due volte: #415–#418 (merge 99c38599, review #899-MERGE-R7) e #422, #428, #432–#434, #423, #424 (merge 9d348907, review #901-MERGE-R7), entrambe APPROVATO CON RISERVE (solo documenti, chiuse nei merge). M1 ha chiesto di riallineare le PR una alla volta.
2. Nessuna attivazione: il piano è acceso di default solo nei compiti in sottofondo; `GAS_SOTTOFONDO_PIANO=0` nel `.env` lo spegne.

---

## §1 SCOPE & ESITO FETTE

- **R7 fetta 5 — piano scritto dal modello**: `FATTA` — f8df4ea (fetta), f0df5f9 (correzione dopo la #890-R7); revisore #888-R7 → #890-R7 → #892-R7 APPROVATO CON RISERVE.
- **Secondo merge di origin/main (PR #422, #428, #432–#434, #423, #424) nel ramo, 2-12**: `FATTA` — 9d348907; conflitti solo nei report, nella bacheca e nella memoria (regola 3); review #901-MERGE-R7 APPROVATO CON RISERVE (riserve di documenti chiuse nello stesso commit).
- **Merge di origin/main (PR #415–#418) nel ramo**: `FATTA` — 99c38599; conflitti solo nei report e nella memoria (regola 3); review #899-MERGE-R7 APPROVATO CON RISERVE (riserve di documenti chiuse nello stesso commit).
- **Riserve BASSE di R7 fetta 4 bis (giro di notte: V-1/V-2/V-3/V-4 bot #408, R-867R7-1)**: `FATTA` in un'altra PR, ramo `claude/r7-notte-riserve` (fuori da questo handoff: ha il suo).
- **Riserve BASSE di R7 fetta 4 (sottofondo: R-853R7-2 join del timer, V-1 docstring di `_termina_processo`, R-853R7-3 test della corsa)**: `DEFERITA — stesso file di questa fetta (modules/sottofondo/__init__.py): dopo il merge della #426`.

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |  10 ++++++
 gas.py                             |  69 +++++++++++++++++++++++++++++++++++++++-
 modules/gate/gate.py               |  11 +++++++
 modules/sottofondo/__init__.py     | 285 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++----------
 reports/bacheca.md                 |   1 +
 reports/diff_sessione.md           |  17 +++++-----
 reports/handoff.md                 | n/d
 reports/piano_r7_fetta5.md         |  66 ++++++++++++++++++++++++++++++++++++++
 reports/roadmap.md                 |   2 +-
 reports/stato_progetto.md          |  11 ++++---
 reports/ultimo_report.md           |  36 ++++++++++-----------
 tests/test_unit_sottofondo.py      | 479 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
```

NB: regola «n/d» — il conteggio di `reports/handoff.md` non è misurabile mentre lo si scrive; tolta la riga di totale.

## §3 GIT LOG --ONELINE (sessione)

```
9d348907 Merge di origin/main (PR #422, #428, #432–#434, #423, #424) nella PR #426
1ee352c7 docs(fine-task): PR #426 riallineata a main, report e handoff col verdetto del merge
99c38599 Merge di origin/main (PR #415–#418) nella PR #426
ed6a6255 docs(fine-task): R7 fetta 5, report, handoff e stato del progetto (PR #426)
f0df5f9c fix(sottofondo): passi prima dell'errore nell'avviso di fallimento, ripiego dei visibili
291a6c56 chore(revisore): memoria review #892 — APPROVATO CON RISERVE
f8df4eae feat(sottofondo): R7 fetta 5, piano a passi scritto dal cervello forte
dcef6edc chore(revisore): memoria review #890 — APPROVATO CON RISERVE
f206f2b7 chore(revisore): memoria review #888 — APPROVATO CON RISERVE
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

Commit f8df4ea: review #888-R7 (primo giro) e #890-R7 (secondo giro, sul diff committato). Commit f0df5f9: review #892-R7. Merge 99c38599: review #899-MERGE-R7. Merge 9d348907: review #901-MERGE-R7. Verdetti integrali, incollati (tolta solo l'indentazione del passaggio fra agenti; nel #892-R7 un carattere U+2028 letterale è scritto come «[U+2028]»).

### Review #888-R7 (primo giro, diff poi corretto)

## VERDETTO: APPROVATO CON RISERVE

Review #888-R7: R7 fetta 5, «piano scritto dal modello». Ho revisionato il diff staged sul ramo claude/r7-fetta5-piano: 5 file, +757/−18, sha256 del diff f0ac4644…. L'indice non è cambiato dopo il commit della memoria.

Prima della review ho letto CLAUDE.md §5, §2, §8 e §9, le voci R7 di reports/stato_progetto.md e la memoria: le lezioni su effimero/forte-only (riga 1265) e su «niente lista a mano di invisibili» (2026-11-25).

**Elementi del diff esaminati**

1. `gas.py:5291` — swap `storia, self.history = self.history, []` prima del turno effimero. Rischio esaminato: la storia vera si perde o viene sovrascritta dal finally del generatore. Esito ok. run_turn effimero fa una copia della lista vuota e nel suo finally rimette la lista vuota. Poi `gas.py:5312` rimette la storia vera DOPO `close()`, quindi l'ordine è giusto. Ho provato il mutante «restore prima di close»: lo prendono `test_round_trip_kernel_vero_piano_strumento_segna_passo` e `test_piano_mai_dai_cervelli_gratuiti`. Se l'eccezione arriva prima dello swap interno, il restore di piano_sottofondo copre comunque.
2. `gas.py:5740` — segna_passo è offerto solo con `nel_sottofondo` e con l'aggancio `_segna_passo_piano`. Nel turno del piano `_offerta = {}`, quindi non viene offerto. Rischio esaminato: offerta fuori dal sottofondo o nel turno del piano. Esito ok. `gas.py:5548` nega lo strumento anche se il modello lo chiama altrove; c'è il test.
3. Regola dei modelli (§2): con `cervello="forte"` la cascata `_cascata_provider("forte")` contiene solo claude-cli (`gas.py:1309`, contesto). Rischio: il piano scritto da un modello gratuito. Esito ok. Con il forte spento il piano è "" e nessun gratuito viene chiamato (c'è il test).
4. `modules/gate/gate.py:787` — segna_passo SAFE con chiavi solo {passo, esito}, passo intero 1–99 (bool escluso) ed esito in elenco fisso, altrimenti DENY. Rischio: testo libero negli argomenti. Esito ok. È ripetuto in `modules/sottofondo/__init__.py:707` contro la lunghezza reale del piano.
5. `modules/sottofondo/__init__.py:1171` — budget dell'avviso finale. Rischio: avviso oltre il tetto e quindi rifiutato. Esito **riserva** (R-888R7-1, sotto).
6. `modules/sottofondo/__init__.py:77` — `_INVISIBILI` è una lista a mano. Esito **riserva** (R-888R7-2).
7. `modules/sottofondo/__init__.py:680` — `_prepara_piano`: un piano già salvato non si riscrive mai; con lavoro già fatto senza piano si resta senza piano; con l'interruttore spento o senza risposta si va avanti come oggi (§9). Esito ok, tutti i rami hanno un test.
8. `modules/sottofondo/__init__.py:1094` — il timer legge `list(piano)`: le voci sono gli stessi dizionari che segna_passo cambia (solo il valore, nessuna modifica della struttura). Rischio: corsa fra thread. Esito ok.
9. Wall of Shame: nessuno slicing della history (gli unici `[:n]` del diff sono su stringhe o liste di passi), `_get_window` e `range(10)` non toccati, nessun output di strumento inventato. Il kernel finto dei test chiama la vera `segna_passo_piano`, e il round-trip §7 usa il kernel vero con ClaudeCliClient finto. Esito ok.

**Test rieseguiti sulla copia dell'indice**

- Ho usato un venv con requirements.txt e requirements-dev.txt: il python di sistema di questo container non ha `openai` e dà 7 rossi falsi.
- `tests/test_unit_sottofondo.py` + `tests/test_unit_gate.py`: 1013 passed.
- `tests/test_unit_kernel.py`: 1210 PASS, 0 FAIL.
- `git diff --cached --check` pulito, 0 caratteri invisibili o di controllo nel diff.

**Finding**

- **R-888R7-1 MEDIA (da chiudere in questa PR, prima del merge)**: in `modules/sottofondo/__init__.py:1171` il budget conta i caratteri grezzi. Il controllo invece misura dopo `avviso.pulisci` (`modules/telegram/avviso.py:125`), che rende ogni invisibile come «<U+XXXX>» (`modules/telegram/bot.py:259`; un U+FE0F diventa 8 caratteri).
  - Con un piano e una risposta lunga l'avviso grezzo arriva sempre a 981 caratteri, quindi il margine è di 19.
  - L'ho provato con `sf.esegui` reale e `rifiuto_senza_costi`: una risposta con 5 «⚠️» porta il testo a 1016 caratteri dopo pulisci → «Operazione negata: testo oltre 1000 caratteri». L'avviso finale non parte e resta solo una riga di log.
  - Senza piano lo stesso testo regge (893). Prima della fetta servivano circa 25 caratteri che si allargano: è un difetto latente preesistente, e questa fetta lo rende probabile.
  - Correzione: misurare con `pulisci` (import pigro, fail-safe) e accorciare la risposta finché `len(pulisci(testo)) <= AVVISO_MAX`. Aggiungere a `tests/test_unit_sottofondo.py:1715` un caso con emoji col selettore di variante (U+FE0F).
- **R-888R7-2 BASSA**: `_INVISIBILI` (`modules/sottofondo/__init__.py:77`) è una lista a mano. Passano U+2066–2069 (controlli bidi), U+00AD, U+061C, U+180E, U+3164, U+FE0F e i tag U+E0000 (provati uno per uno). Questi caratteri arrivano nel prompt delle riprese e nella riga dell'avviso, dove si allargano anche loro (aggravano R-888R7-1). Usare le categorie unicodedata, come `rendi_visibili`, più i selettori di variante.
- **R-888R7-3 COSMETICA**: sulle chiamate negate al cancello, `gas.py:2935` mette nel diario i primi 10 caratteri liberi di «esito», contro il commento «solo numero ed esito, mai altro». Scrivere l'esito solo se è nell'elenco, altrimenti «?». Anche la frase «niente testo … nella storia» del commento a `gas.py:4617` è imprecisa: gli argomenti della chiamata entrano comunque nella storia insieme al messaggio assistant, come per ogni strumento.
- **R-888R7-4 BASSA (dichiarata, la scelta SAFE la condivido)**: con la finestra contaminata, una pagina letta può far segnare passi «fatto» che non lo sono. Alla ripresa la nota dice di non rifarli, e l'avviso li dà per «riusciti». Non è un'azione verso l'esterno: il modello potrebbe mentire anche nella risposta finale, e UNCERTAIN chiederebbe una firma per ogni passo. Va aggiunto ai «Limiti dichiarati» di `reports/piano_r7_fetta5.md`. Facoltativo: segnare nell'avviso i passi segnati dopo una lettura.
- **R-888R7-5 COSMETICA**:
  - La docstring di `gas.py:5282` dice «il piano nasce dal solo compito», ma nel messaggio system entrano i pin (memoria, recap, lezioni). Non apre una fuga: il turno va solo al forte.
  - Il testo del piano finisce poi nella storia condivisa con il turno vero, come già il compito. I nomi dei lead restano protetti dal blocco esteso dei nomi.
  - Il costo reale è di almeno 2 chiamate al forte per compito (il piano, più l'ultimo segna_passo che da solo consuma un'iterazione: il round-trip lo mostra con 4 chiamate). Il piano dichiara «una chiamata in più».
  - Con `GAS_SOTTOFONDO_PIANO=0` gli avvisi di `_ripulisci` e di `ferma` leggono comunque un piano già salvato.

Risposte ai 4 punti:
1. Lo swap e l'ordine close→restore sono corretti e protetti dai test.
2. SAFE va bene, con R-888R7-4 da dichiarare.
3. Il piano nel prompt delle riprese è marcato come traccia, nasce senza storia né strumenti e passa la pulizia (da rafforzare con R-888R7-2). Ok.
4. Il consumo di iterazioni è accettabile, ma il costo va dichiarato meglio (R-888R7-5).

**Rischi esclusi esplicitamente**

- Non ho provato il turno del piano con il vero `claude -p` (il binario non c'è in questo ambiente) né l'invio reale su Telegram: ho verificato solo con ClaudeCliClient finto e con l'invio intercettato.
- Non ho rieseguito `tests/test_unit_web_browser.py` (bwrap assente in questo container, rossi anche su main secondo l'agente) né le altre suite pytest fuori da sottofondo, gate e kernel.

Memoria del revisore: aggiunta la riga contatore #888-R7 e una lezione nuova («un tetto di lunghezza va misurato con la stessa funzione del controllo, che può allungare il testo»). Commit atomico f206f2b, che contiene solo `/home/user/Gas/.claude/agents/memoria_revisore.md`.

Script di riproduzione di R-888R7-1: `/tmp/claude-0/-home-user-Gas/6b6665e9-5065-5edc-9b16-911004c2f355/scratchpad/prove/avviso_vs16b.py`. Si lancia con l'argomento `/tmp/claude-0/-home-user-Gas/6b6665e9-5065-5edc-9b16-911004c2f355/scratchpad/idx`, la copia dell'indice.

### Review #890-R7 (secondo giro, diff committato in f8df4ea)

## VERDETTO: APPROVATO CON RISERVE

Review #890-R7, secondo giro dopo la #888-R7. Ho revisionato il diff staged su claude/r7-fetta5-piano rispetto a HEAD f206f2b: 5 file, +846/−18, sha256 del diff 61c246eb…. Il diff era identico prima e dopo il commit della memoria. Letture fatte prima della review: CLAUDE.md §5/§8/§9, le voci R7 di reports/stato_progetto.md e la memoria del revisore.

**I finding della #888-R7 sono chiusi:**
- R-888R7-1 MEDIA: chiusa.
- R-888R7-2 BASSA: chiusa.
- R-888R7-3 COSMETICA: chiusa.
- R-888R7-4 BASSA e R-888R7-5 COSMETICA: dichiarate in reports/piano_r7_fetta5.md, che fa parte del diff.

**Elementi del diff esaminati**

- modules/sottofondo/__init__.py:994 — `_entro_il_tetto` misura il testo con `avviso.pulisci`. Oltre AVVISO_MAX lo taglia con `tronca_visibile(testo, AVVISO_MAX - 1)`.
  - Rischio esaminato: il testo tagliato supera ancora i 1000 caratteri, oppure il taglio cambia un testo già nel tetto.
  - Prova: fuzz su 20000 testi con emoji + U+FE0F, tag U+E0041, surrogati, U+3164, «<» letterali, \r\n e \t. Risultato: 0 testi oltre 1000 dopo la pulizia, 0 rifiuti di `rifiuto_senza_costi`, 0 testi cambiati quando erano già nel tetto, «…» sempre presente quando taglia.
  - Esito: ok.
- modules/sottofondo/__init__.py:1003 — `_avvisa` applica il tetto a ogni avviso del sottofondo (fine compito, timer, ferma, ripulitura, ripresa).
  - Rischio esaminato: un chiamante passa una propria callback che aggira il tetto.
  - Verificato: gas.py:7442, gas.py:7431 e gas.py:5688 usano tutti la callback di default.
  - Esito: ok.
- modules/sottofondo/__init__.py:622 — `_visibile` ora usa `rendi_visibili(ch) == ch`, lo stesso criterio di Telegram.
  - Rischio esaminato: un invisibile resta nel passo.
  - Prova: il mutante «solo categorie C» viene preso dal test parametrico.
  - Esito: ok. Il ripiego a modules/sottofondo/__init__.py:625 è in riserva (vedi sotto).
- modules/sottofondo/__init__.py:1204 — avviso di fallimento: `_con_passi` mette la riga dei passi IN CODA, dopo l'errore.
  - Rischio esaminato: è proprio la riga che il taglio in coda toglie per prima.
  - Esito: riserva (R-890R7-1).
- gas.py:2935 — il diario di `segna_passo` registra solo `passo=<0..999 o ?>` ed `esito=<fatto|fallito|?>`.
  - Rischio esaminato: testo libero nel diario sui DENY, oppure un'eccezione con valori strani.
  - Prova: con esito di tipo lista o dict il confronto `in` sulla tupla non solleva; bool, float e stringhe danno «?».
  - Esito: ok.
- modules/gate/gate.py:787 — cancello SAFE solo con le chiavi {passo, esito}, passo intero 1..99 non bool, esito dell'elenco. Argomenti non-dict danno DENY (`_parse_args`).
  - Esito: ok.

**Riserve**

- **R-890R7-1 BASSA**: nell'avviso di fallimento la riga dei passi sta dopo l'errore (modules/sottofondo/__init__.py:1204). Con un titolo o un errore pieni di invisibili, il taglio di `_entro_il_tetto` toglie per intera proprio l'informazione nuova della fetta.
  - Provato: titolo di 79 U+200B + «x», errore «errore U+200B» × 40. L'avviso viene accettato a 1000 caratteri, ma «non segnati 2» manca.
  - Nel ramo riuscito il rischio è minore: la riga dei passi precede la risposta.
  - Correzione suggerita: la riga dei passi prima dell'errore, oppure tagliare solo la parte libera misurandola con `pulisci`.
- **R-890R7-2 COSMETICA**:
  - Il ripiego di `_visibile` (modules/sottofondo/__init__.py:625) non segue `rendi_visibili`: mancano gli Zs diversi dallo spazio e `_INVISIBILI_EXTRA`. Non ha test: il mutante sul ripiego sopravvive. In pratica è codice morto, perché modules/telegram/bot.py importa solo librerie standard.
  - `tronca_visibile` usa `a_capo=False`: un futuro avviso con «\n» oltre il tetto mostrerebbe `<U+000A>`. Oggi non succede, perché tutte le parti passano da `_breve`, che compatta gli spazi.
- **Nota di processo**: la voce «R7 fetta 5» e le riserve #888-R7/#890-R7 non sono ancora in reports/stato_progetto.md. Vanno tracciate lì prima del commit / fine-task (regola del gate).

**Wall of Shame e guardrail**
- Nessuno slicing della history: lo swap in `piano_sottofondo` (gas.py:5285) sostituisce l'oggetto, non lo taglia.
- `_get_window`, il tetto di 10 iterazioni e il cap di 8k non sono toccati.
- Nessuna simulazione di output dei tool: il round-trip §7 usa il kernel vero con un `claude -p` finto al livello del runner.
- Eccezioni: tutte intercettate e loggate, senza propagazione (§9).

**Test, tutti su una copia dell'indice con il venv del scratchpad**
- tests/test_unit_sottofondo.py + tests/test_unit_gate.py: 1027 passed.
- tests/test_unit_kernel.py: 1210 PASS 0 FAIL. Al primo giro T79a era rosso solo perché nella copia non c'erano file indicizzati per `git ls-files`; dopo `git add -A` nella copia è verde.
- manutenzione + avvisa_operatore + notte + claude_cli: 408 passed.
- Nelle righe aggiunte: 0 caratteri invisibili (categorie C*), `git diff --cached --check` pulito.

**Rischio escluso (non verificato)**
- Invio reale su Telegram (conteggio in UTF-16 lato API) e comportamento con un `claude -p` vero: non riproducibili qui senza token e rete. I test usano la callback e il runner finti.
- Il ripiego di `_visibile` non è esercitato (vedi R-890R7-2).

**Memoria**: riga `#890-R7` e una lezione (taglio in coda e ordine delle parti importanti) aggiunte in /home/user/Gas/.claude/agents/memoria_revisore.md, committate da sole con `scripts/commit_memoria_revisore.sh` (dcef6ed). Gli altri file staged non sono stati toccati.

File utili:
- /home/user/Gas/modules/sottofondo/__init__.py
- /home/user/Gas/gas.py
- /home/user/Gas/modules/gate/gate.py
- /home/user/Gas/tests/test_unit_sottofondo.py
- /home/user/Gas/reports/piano_r7_fetta5.md
- prove: /tmp/claude-0/-home-user-Gas/6b6665e9-5065-5edc-9b16-911004c2f355/scratchpad/prove890/fuzz_tetto.py e /tmp/claude-0/-home-user-Gas/6b6665e9-5065-5edc-9b16-911004c2f355/scratchpad/prove890/coda_ko.py

### Review #892-R7 (commit f0df5f9)

## VERDETTO: APPROVATO CON RISERVE

Review #892-R7. Diff staged su claude/r7-fetta5-piano: 2 file, +51/−5, sha256 del diff 6b1528da…. Il diff staged non è cambiato. Ho letto CLAUDE.md (sezioni 5, 8 e 9), reports/stato_progetto.md (le voci R7) e la memoria del revisore.

**Elementi del diff esaminati**
- `modules/sottofondo/__init__.py:1211` — con un piano, l'avviso di fallimento ora dice «… non è riuscito. {riga} Errore: {errore}». Rischio esaminato: il taglio in coda di `_entro_il_tetto` toglieva i passi invece dell'errore. Ho rimesso l'ordine vecchio in una copia dell'indice e `test_avviso_di_fallimento_passi_prima_dell_errore` fallisce. Esito: ok, R-890R7-1 chiusa.
- `modules/sottofondo/__init__.py:1208` — `errore_breve` si calcola una volta sola, e senza piano il testo è identico a prima. Rischio esaminato: qualcuno legge il vecchio formato. Ho cercato «non è riuscito» in tutto il repo: la lettura a voce costruisce la sua frase da sola, quindi nessun chiamante rotto. Esito: ok.
- `modules/sottofondo/__init__.py:630` — nuovo ripiego di `_visibile`: `isprintable()` meno i selettori di variante e una lista di riempitivi. Rischio esaminato: che il ripiego sia diverso dal criterio di Telegram. Ho confrontato i due criteri su tutti i 1.114.112 code point, con l'import di bot fatto fallire.
  - Più stretto solo su \t e \n: innocuo, `_breve` li compatta comunque.
  - Più lasco solo su U+0338, che sta in `_INVISIBILI_EXTRA` (`modules/telegram/bot.py:246`) ma manca nella lista copiata.
  - Esito: riserva cosmetica (R-892R7-2).
- `tests/test_unit_sottofondo.py:1987` — test parametrico che intercetta `builtins.__import__`. Rischio esaminato: un test vuoto che non passa davvero dal ripiego. Il mutante «solo categorie C» lo fa fallire su \xa0 e [U+2028], quindi il ripiego viene davvero esercitato. Esito: ok.
- `tests/test_unit_sottofondo.py:1982` — caso senza piano, controllato sul testo esatto. Esito: ok.

**Finding**
- **R-892R7-1 BASSA** (c'era già prima, non è una regressione): il titolo è `_breve(job["compito"], 80)`, cioè limitato sul testo grezzo. Reso visibile da `avviso.pulisci` può arrivare a 720-800 caratteri: un tag U+E00xx diventa 9 caratteri, U+10FFFD ne diventa 10. Con 80 tag U+E0041 nel titolo l'avviso è di 1000 caratteri e non viene rifiutato, ma la riga dei passi resta tagliata a metà. Vale anche per l'avviso di successo e per gli altri avvisi.
  - Il test usa U+200B (8 caratteri), che ci sta, quindi non lo vede.
  - Rimedio: titolo con `tronca_visibile(job["compito"], 80)`, che limita la forma resa e non cambia con `pulisci`; oppure dichiarare il limite.
- **R-892R7-2 COSMETICA**: nel ripiego manca U+0338, l'unica differenza su tutti i code point. L'impatto è quasi nullo: `modules/telegram/bot.py` importa solo la libreria standard, quindi il ripiego scatta solo con bot.py rotto. Rimedio: aggiungere 0x0338, oppure mettere la lista in un modulo senza dipendenze importato da entrambi.

**Antipattern e regole del progetto**: nessun taglio diretto della storia e nessuna simulazione dell'output dei tool; `_KernelPiano` è un finto kernel che esiste solo nei test. Non c'è nessuna funzione nuova di produzione senza type hints. Il ripiego non può sollevare eccezioni, perché lavora su un carattere alla volta di una stringa.

**Test**: `tests/test_unit_sottofondo.py` dà 206 passed col venv della scratchpad. Col python di sistema 7 falliscono solo per `openai` assente, perché lanciano gas.py in un sottoprocesso: è un problema dell'ambiente, non del codice.

**Rischio escluso**: non ho verificato la resa reale su Telegram, cioè come il client mostra U+0338 o un titolo pieno di tag nell'avviso. Non si riproduce qui senza bot e token; ho controllato solo la lunghezza dopo `pulisci` e l'assenza di rifiuto da `rifiuto_senza_costi`. Non ho rilanciato la suite completa del motore: il diff tocca solo il modulo del sottofondo e il suo test.

**Memoria**: aggiunta la riga #892-R7 con una lezione (confrontare una lista copiata a mano su tutti i code point; un taglio in coda protegge la parte importante solo se ciò che la precede è limitato nella forma resa). Committata da sola con `scripts/commit_memoria_revisore.sh`: commit 291a6c5, HEAD ora è 291a6c5. Il diff staged è intatto, quindi `bash scripts/segna_review_ok.sh` resta valido sullo stesso diff.

File utili:
- /home/user/Gas/modules/sottofondo/__init__.py
- /home/user/Gas/tests/test_unit_sottofondo.py
- /home/user/Gas/.claude/agents/memoria_revisore.md
- /tmp/claude-0/-home-user-Gas/6b6665e9-5065-5edc-9b16-911004c2f355/scratchpad/r892/parita.py (confronto su tutti i code point)
- /tmp/claude-0/-home-user-Gas/6b6665e9-5065-5edc-9b16-911004c2f355/scratchpad/r892/taglio.py (prova del titolo pieno di invisibili)

### Review #899-MERGE-R7 (merge di origin/main 1e5aace5, commit 99c38599)

## VERDETTO: APPROVATO CON RISERVE

Review #899-MERGE-R7 (sotto-chat di M1). Merge in corso di origin/main 1e5aace5 (PR #415–#418, Mani alla voce) nel ramo claude/r7-fetta5-piano (PR #426, HEAD ed6a6255). Diff staged rispetto a HEAD: 14 file, +1794/−40, sha256 abcf98e7…

**Controlli meccanici, tutti ok**
- `git ls-files -u` è vuoto. Nessun marcatore di conflitto nei 5 file che erano in conflitto né nel resto dell'indice. `git diff --cached --check` è pulito. Albero di lavoro uguale all'indice (prima della mia riga in memoria).
- Gli 11 file toccati solo da main sono identici a MERGE_HEAD (blob uguali): esecutore, cassetta, esiti, bot.py, voice/server.py, ci.yml, .gitignore, piano, i due test e .claude/esecutore_richieste.md.
- I 9 file toccati solo da noi sono identici a HEAD: gate.py, sottofondo, test_unit_sottofondo.py, bacheca, piano_r7_fetta5, roadmap, handoff, ultimo_report, diff_sessione (regola 3 rispettata).

**Elementi del diff esaminati**
- `gas.py:436` — riga di prompt «RICHIESTE DI SVILUPPO» portata da main. Rischio: che il merge automatico la perda o la mescoli con il nostro delta. Risultato: indice meno HEAD dà esattamente questa sola aggiunta, uguale al diff base..main. **ok**
- `gas.py:5289` (piano_sottofondo), `gas.py:4624` (STRUMENTO_SEGNA_PASSO), `gas.py:5556` (ramo segna_passo), `gas.py:2939` (riga del diario). Rischio: perdita o spostamento del delta della #426. Risultato: indice meno MERGE_HEAD è identico al diff base..HEAD (confrontato hunk per hunk, a meno dei numeri di riga). **ok**
- `gas.py:5749` — nell'offerta del sottofondo resta il filtro su avvisa_operatore e c'è segna_passo solo con l'aggancio. Rischio: interazione con le novità di main. Risultato: main non tocca quest'offerta. Nel codice di main, sviluppo, telegram e voce non nominano mai sottofondo, nel_sottofondo o segna_passo. **ok**
- `modules/sviluppo/cassetta.py:526` — `controllo_in_sottofondo`. Rischio: collisione di nome o di stato con modules/sottofondo. Risultato: è un thread del bot Telegram che lavora solo su rete GitHub e file di stato; non c'è nessun legame. **ok**
- `.github/workflows/ci.yml:223` — passo «esecutore suite» di main. Il passo «sottofondo suite» resta a `.github/workflows/ci.yml:245`. `.gitignore:64` copre il file di stato nuovo. **ok**
- `.claude/agents/memoria_revisore.md:1846` e `.claude/agents/memoria_revisore.md:1847`. Rischio: righe perse nell'unione. Risultato: indice = base + righe nuove di main (#888-MV…#900-MV) + righe nuove nostre (#888-R7, #890-R7, #892-R7). Nessuna riga persa né estranea, verificato con un confronto per molteplicità. I blocchi sono in ordine lato per lato e non intercalati per numero, come nei merge precedenti: va bene.
- `reports/stato_progetto.md:4` è la riga di main con la nostra voce in testa. `reports/stato_progetto.md:394` è il testo di main più le aggiunte (ve #414 V-4 e riserve dell'handoff #418), in coda e coerenti. «Prossime: F4, F5» del ramo è caduto correttamente perché main le dà fatte. La riga 408 (R7 fetta 4) è nella versione del ramo, che main non aveva cambiato. Nessuna intestazione di voce doppia (contate su HEAD, main e indice). **ok**
- Contesto (fuori dal diff): `modules/gate/gate.py:787` (segna_passo ad argomenti fissi) è invariato. `.claude/perimetro_review.txt:16` mette nel perimetro verifica_esterna.md ma non esecutore_richieste.md (vedi R-899MR7-1).

**Test eseguiti da me su una copia dell'indice** (venv della scratchpad): 1514 passed su sottofondo, gate, esecutore, cassetta, esiti, avvisa_operatore, manutenzione e telegram_voce. Kernel: 1210 PASS, 0 FAIL. Un primo giro ha dato 1 rosso falso di ambiente (copia senza git, quindi T79a vedeva 0 file e test_gitignore dava 128). Rifatto con git nella copia: tutto verde.

**Riserve**
- **R-899MR7-1 — MEDIA, solo documenti.** I verdetti scritti DOPO l'handoff della #418 esistono solo su GitHub e in nessun file del repo:
  - verifica esterna #418 V-2 MEDIA: `.claude/esecutore_richieste.md`, il prompt fisso dell'agente cloud che mergia le PR, non è in `.claude/perimetro_review.txt`; l'ho verificato, è assente;
  - bot #417 V-1 (richiesta con PRESA senza ESITO bloccata in silenzio) e V-3 (manca il test completo di comando_merge): il bot chiede di chiuderle PRIMA di attivare F5;
  - bot #417 V-4 (check verifica-bot non filtrato per app) e V-5;
  - bot #418 V-1 (`_domande_potate` ordina per «quando» e non per «chiesto») e V-2;
  - ve #417 V-1, V-2, V-3 e ve #418 V-3, V-4, V-5.

  Fonti: commenti issuecomment-7264805856 sulla #417 e issuecomment-7264834971 sulla #418 (questa è la CORREZIONE; il commento precedente era di un altro task), più l'ultima review del bot su 9634e40c e su 23d60745. Rimedio: una frase nella voce «Mani alla voce» di stato_progetto, prima di segna_review_ok. L'attivazione di F5 è una decisione aperta dell'operatore, e senza questa frase si perdono le condizioni poste dai verificatori.
- **R-899MR7-2 — BASSA, solo documenti.** Dall'handoff della #418 mancano ancora in stato:
  - §0.5: dopo i merge (avvenuti oggi alle 17:29) serve GAS_RICHIESTE_AUTORI nel .env con anche il login dell'esecutore, poi il riavvio del bot Telegram e del server voce. Lo stato dice solo «GAS_RICHIESTE_AUTORI nel .env»;
  - nota #891-MV: in una chat di gruppo anche l'id dell'operatore deve stare in TELEGRAM_ALLOWED_IDS, altrimenti fail-closed;
  - cosmetiche #888/#889/#890/#897/#900-MV;
  - note basse del bot #415 su 34430330.

  Si può fare insieme a R-899MR7-1.

Le due correzioni toccano solo reports/stato_progetto.md, fuori dal perimetro: non serve un nuovo giro del revisore. Lancia segna_review_ok solo DOPO aver messo in stage la correzione dello stato e la memoria (vedi sotto), altrimenti l'hash non corrisponde.

**Rischi esclusi (non verificati)**
- Comportamento reale sul Mac e su Telegram di «mergia N», della conferma a voce e del riavvio: non riproducibile qui.
- Esecutore F5 non eseguito: è inattivo e mancano le credenziali.
- test_unit_voice_server.py non rieseguito: server.py è byte-identico a main e la CI di main l'ha già coperto.
- CI del merge non vista: il merge non è ancora committato né pushato.

**Memoria**
- Riga #899-MERGE-R7 più una lezione aggiunte in coda a /home/user/Gas/.claude/agents/memoria_revisore.md, solo nel working tree (stato MM).
- `bash scripts/commit_memoria_revisore.sh` eseguito: si è fermato da sé come previsto («fatal: cannot do a partial commit during a merge», warning in gas_debug.log, rc 0). HEAD resta ed6a6255, MERGE_HEAD e indice sono intatti.
- Serve `git add .claude/agents/memoria_revisore.md` prima di segna_review_ok e del commit del merge.

Lezione nuova: con PR impilate (#415→#418) la regola 3 va applicata a OGNI PR mergiata. Per ciascuna si leggono l'ultima review del bot e i commenti «Verifica esterna», tenendo l'ultimo o la CORREZIONE. La verifica esterna può avere una MEDIA che il bot non ha.

Nota dell'agente principale: R-899MR7-1 e R-899MR7-2 chiuse nello stesso commit del merge (frase nella voce «Mani alla voce» di `reports/stato_progetto.md`), prima di segna_review_ok, come indicato.

### Review #901-MERGE-R7 (merge di origin/main 83bf828a, commit 9d348907)

## VERDETTO: APPROVATO CON RISERVE

Review #901-MERGE-R7 (sotto-chat R7 di M1). Merge in corso di origin/main 83bf828a (PR #422, #428, #432–#434, #423, #424) in claude/r7-fetta5-piano (PR #426, HEAD 1ee352c7). Merge base: 1e5aace5. Rispetto a HEAD lo staged ha 29 file, +2916/−201; lo sha256 del diff, preso prima della mia riga di memoria, è fb8e6bf4.

### Il merge è fedele
- `git ls-files -u` è vuoto, `--check` è pulito, non ci sono marcatori né caratteri Cf o CR nelle righe aggiunte, e l'indice coincide col working tree. L'unica eccezione è la memoria, vedi sotto.
- I 25 file portati da main sono identici a MERGE_HEAD, blob per blob. Comprende `scripts/bot_esito.py`, `modules/memory/store.py`, `modules/crm/*`, `scripts/crm/*`, `scripts/voce/*`, `clients/voice/*` e i 7 test o fixture.
- I 5 file che ha solo la #426 sono identici a HEAD (gate.py, sottofondo, test_unit_sottofondo, piano_r7_fetta5, roadmap). Handoff, ultimo_report e diff_sessione sono identici a HEAD.
- `.claude/agents/memoria_revisore.md` è la versione di main più le nostre 8 righe (#888-R7 … #899-MERGE-R7): nessuna riga persa da nessuno dei due lati, nessuna riga estranea.
- `reports/bacheca.md` è la versione di main più la nostra riga, messa nell'ordine di data giusto.
- `reports/stato_progetto.md`:
  - la testata è la nostra voce del 2-12 davanti alla riga di main;
  - la voce «Mani alla voce» è quella di HEAD (main non l'aveva cambiata);
  - la voce «Voce, modello italiano» è quella di main più le V-1/V-2 COSMETICHE della verifica esterna #422 su d72ab894, che ho controllato sul commento su GitHub;
  - le righe R7 fetta 4 e fetta 5 sono quelle di HEAD.

### Elementi del diff esaminati
- `gas.py:5385`: `piano_sottofondo` scambia la storia con [] e la rimette nell'ordine close→restore. Rischio: il nuovo `_esito_firma_in_storia` di main (`gas.py:4023`) legge prima `self.history`, che con lo scambio è vuota. Il piano però gira solo nel processo in sottofondo (`gas.py:5378` `per_sottofondo`), mentre applica e recupera firma li chiama il bridge (`gas.py:4250`). La storia vuota non ha niente da comprimere, quindi il riepilogo coi tag di #423 non entra in gioco. Esito: ok.
- `gas.py:5652`: ramo `segna_passo`, negato fuori dal sottofondo e senza l'aggancio. Rischio: che il merge l'abbia toccato. Il `gas.py` dell'indice è uguale a `git merge-file` a tre vie (base, HEAD, MERGE_HEAD). Main porta solo le 5 parti della #423 (firme, clear tracciato, tag nel riepilogo), lontane dalle nostre. Esito: ok.
- `gas.py:5845`: `STRUMENTO_SEGNA_PASSO` è offerto solo con `_segna_passo_piano`. `gas.py:2982`: riga del diario con solo numero ed esito. Tutte e 5 le parti della #426 sono presenti insieme a quelle di main (`gas.py:1552`, `gas.py:2488`, `gas.py:4054`). Esito: ok.
- `gas.py:2488`: il `clear` voluto ora scrive `registra_azzeramento_storia`. Rischio: interazione col sottofondo. Il sottofondo non chiama `clear` e `modules/sottofondo/__init__.py` non usa lo store. Esito: ok.
- `scripts/bot_esito.py:263` (`_INTESTAZIONE_ANNIDATA`): l'ultimo verdetto del bot sulla #424 è sull'head finale 931729e7 (2-12, 00:52). È successivo all'handoff della #424 e al riallineamento 5ef69f7e. Contiene una V-2 BASSA nuova che non è in nessun file. Esito: riserva R-901MR7-1.
- `scripts/bot_esito.py:129` (`_FINDING_GRAVITA`, la regola R-159-3) è quadratica su righe lunghe con molti id senza parentesi. Lo dicono il §7 e l'ultimo_report di main, ma nello stato non c'è. L'unico R-159-3 in `reports/stato_progetto.md:231` è «R-159-3 (falsi blocchi)» tra le CHIUSE, cioè un'altra cosa. Esito: riserva R-901MR7-2.

### Le mie misure
- pytest:
  - sottofondo, gate, verifica_bot: 1846 passed;
  - crm, voce_ascolto: 641 passed.
- kernel (`python tests/test_unit_kernel.py`): 1224 PASS, 1 FAIL. Il FAIL è T31g, perché in questo ambiente manca `fastembed` (`VectorStore.available=False`). T31g e `modules/memory/vectors.py` non sono toccati da nessuno dei due lati. Le tue 1225 PASS sono coerenti con un ambiente che ha fastembed.

### Regola 3: verdetti su GitHub delle PR mergiate
Ho letto l'ultima review del bot di #422, #428, #432, #433, #434, #423 e #424, e gli ultimi commenti di verifica esterna.
- Sono già nello stato: #422 d72ab894, #428 01c5a727, #432 49f9183a, #434 4b17b75d, #423 4b5ccc29 (R-916-1), #424 e222d635 e 4981588b.
- Le COSMETICHE della #433 su 4da4568d: la V-1 è chiusa nel piano (`reports/funnel/piano_editoriale_luca.md:274`), la V-2 (descrizione della PR) non serve più.
- Mancano:
  - **R-901MR7-1, BASSA, documentazione.** Ultimo verdetto del bot sulla #424, su 931729e7, V-2 BASSA. Passa una riga minore confermata con dentro un id annidato seguito da una parentesi qualsiasi e poi da una gravità minuscola, per esempio «V-1 (BASSA) — refuso. V-2 (sicurezza) x: bypass del gate», con V-2 assente dal campo. Su main era un NO. Cause: `_INTESTAZIONE_ANNIDATA` (`scripts/bot_esito.py:263`) vuole un separatore dopo la parentesi, e `_ID_CON_GRAVITA` (`scripts/bot_esito.py:257`) non salta la parentesi. `grep` di «931729e7» e di «_INTESTAZIONE_ANNIDATA» sui report dà 0 risultati. Va aggiunta in `reports/stato_progetto.md:21` tra le «Aperte, BASSE», prima del segno. La V-1 dello stesso verdetto è la «[media]» di 4981588b, già nello stato.
  - **R-901MR7-2, BASSA, documentazione.** «Preesistente: R-159-3 (`_FINDING_GRAVITA`) quadratica su righe lunghe con tanti id senza parentesi (lentezza, non crash: tetto 1 MB)», presa dal §7 dell'handoff e dalla riga 29 dell'ultimo_report di main. Va aggiunta in `reports/stato_progetto.md:21`. La tua verifica di «R-159-3 nello stato» ha trovato l'id, ma con un altro significato.
  - **R-901MR7-3, COSMETICA.** `reports/stato_progetto.md:21` dice ancora «il 2-12 ha dato l'ok al merge (lo fa M1)», ma la #424 è MERGIATA il 2-12 (83bf828a): va scritto come per #423 e #428. Restano fuori anche due note dal §7 di main: quella COSMETICA #896-BOT (con la coda del verdetto non riconosciuta l'etichetta decide anche lì, il che rende imprecisa la frase «nella coda del verdetto l'etichetta non decide») e quella #888-BOT / bot su 7bab85b9 («Nessun finding di gravità alta» blocca, verso sicuro). Sono coperte in sostanza: aggiungerle è facoltativo.
- Il resto che mi avevi chiesto di controllare è presente: e222d635, R-896-1, R-895-2/3, R-914-2 (come 160510f1 in `reports/stato_progetto.md:22`), R-916-1 (`reports/stato_progetto.md:9`) e la decisione sulla gravità minuscola (riga 21, «le parole minuscole del corpo non decidono più», più il limite dichiarato).

### Rischi esclusi (non verificati)
- Non ho rivisto il codice di main in sé (#423 firme e CRM, #424 classificatore, #422 voce): è già passato dalle loro review. Ho controllato solo l'interazione con la #426 e la fedeltà dei blob.
- Non ho lanciato le suite web, telegram, esecutore, notte e manutenzione: nessuno dei due lati le tocca in questo intervallo, tranne quelle che hai già lanciato tu.
- Non ho riletto i commenti di verifica esterna più vecchi dell'handoff finale della loro PR (#423 su 783332f8, #428 su 160510f1, #424 su 56ef6481): erano già coperti dalle review #912/#913-MB, #914-MERGE e #916-BOT.
- Niente prova sul Mac.

### Memoria e passi prima del segno
- Ho aggiunto la riga #901-MERGE-R7 e una lezione in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md`.
- `scripts/commit_memoria_revisore.sh` è uscito senza errori ma non ha committato: git rifiuta un commit parziale durante un merge, e lo script lo ha registrato in gas_debug.log. Il file ora è `MM`, cioè la versione nell'indice non contiene la mia riga.
- Prima del commit del merge:
  1. porta R-901MR7-1 e R-901MR7-2 (e, se vuoi, la R-901MR7-3) in `reports/stato_progetto.md`;
  2. `git add .claude/agents/memoria_revisore.md reports/stato_progetto.md`;
  3. `bash scripts/segna_review_ok.sh`. L'hash cambierà rispetto a fb8e6bf4.

Nota dell'agente principale: R-901MR7-1, R-901MR7-2 e R-901MR7-3 (con le due note facoltative) portate in `reports/stato_progetto.md` nello stesso commit del merge 9d348907, prima del segno, come indicato.

## §5 DELTA TEST DEL MOTORE

- `tests/test_unit_sottofondo.py`: 137 → 206 test (`python -m pytest -q tests/test_unit_sottofondo.py` → `206 passed`). Con `tests/test_unit_gate.py` (+9 casi di `segna_passo` nel file del sottofondo): `969 passed` alla base 4c6b658 → `1027 passed` (f8df4ea) → `1038 passed` (f0df5f9).
- `tests/test_unit_kernel.py` (script): `=== RIEPILOGO: 1210 PASS, 0 FAIL ===` (prima e dopo: la suite del kernel non cambia).
- manutenzione + avvisa_operatore + notte + claude_cli: `408 passed`.
- Sul merge 9d348907: sottofondo + gate + crm + verifica_bot + voce_ascolto + notte + manutenzione + avvisa_operatore `2818 passed`; kernel `1225 PASS, 0 FAIL` (main ha aggiunto test: prima 1210).
- Sul merge 99c38599: sottofondo + gate + esecutore + cassetta + manutenzione + avvisa_operatore `1339 passed`; telegram_voce + voice_server + esiti + richieste + notte `687 passed`; kernel `1210 PASS, 0 FAIL`.
- Tutte le altre suite pytest verdi tranne `tests/test_unit_web_browser.py`: 34 rossi identici anche su origin/main in questo container (bwrap assente), fuori scope.

## §6 STATO CI

`gh run list` non è disponibile qui (solo `gh api`): check-run lette con `gh api repos/Gasss23/Gas/commits/<sha>/check-runs`.

- f206f2b7, dcef6edc, 291a6c56: nessuna run su questi SHA (pushati insieme a f8df4eae e f0df5f9c).
- f8df4eae, f0df5f9c: handoff-check failure (l'handoff della sessione precedente non dichiarava questi file), unit-suite success.
- ed6a6255 (primo commit di fine-task): unit-suite, handoff-check e verifica-bot success.
- 99c38599 (primo merge di main): unit-suite e handoff-check success; verifica-bot cancelled (testa cambiata durante la verifica).
- 1ee352c7 (secondo commit di fine-task): unit-suite, handoff-check e verifica-bot success.
- 9d348907 (secondo merge di main): run in corso alla scrittura dell'handoff.
- Commit di fine-task con questo handoff: run non ancora disponibile alla scrittura dell'handoff.

## §7 RISERVE APERTE

- **R-892R7-1 BASSA** (preesistente): titolo dell'avviso limitato sul testo grezzo; con caratteri invisibili «lunghi» la riga dei passi può restare tagliata (rimedio: `tronca_visibile` sul titolo).
- **R-892R7-2 COSMETICA**: al ripiego di `_visibile` manca U+0338 (scatta solo con modules/telegram/bot.py rotto).
- **R-888R7-4 BASSA** (dichiarata): a finestra contaminata una pagina può far segnare «fatto» un passo.
- **R-888R7-5 COSMETICA** (dichiarata): costo di almeno una chiamata in più al forte; pin nel piano; avvisi coi passi di un piano già salvato anche col piano spento.
- Chiuse in questa sessione: R-888R7-1 MEDIA, R-888R7-2, R-888R7-3, R-890R7-1, R-890R7-2.
- Riportata in `reports/stato_progetto.md` dall'handoff della #414 (regola 3): verifica esterna #414 V-4 COSMETICA.
- Riportate in `reports/stato_progetto.md` nel secondo merge di main (regola 3): cosmetiche dell'ultima verifica esterna #422 (CRLF in installa.sh, nome del modello non pulito nel log) e riserve della #424 (R-901MR7-1 BASSA: id annidato seguito da parentesi nel classificatore del bot; R-901MR7-2 BASSA preesistente: regola R-159-3 quadratica).
- Riportate in `reports/stato_progetto.md` nel merge di main (regola 3): riserve dell'handoff della #418 e dei verdetti su GitHub delle #417/#418, tra cui la verifica esterna #418 V-2 MEDIA (prompt dell'esecutore fuori dal perimetro di review: da decidere prima di attivare F5).

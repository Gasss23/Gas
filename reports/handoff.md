# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-11-30 — R7: riserve BASSE del sottofondo e note della PR #426 (sotto-chat di M1), PR #431 (contiene la #426)

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #431 (https://github.com/Gasss23/Gas/pull/431), DOPO la PR #426 (https://github.com/Gasss23/Gas/pull/426) che contiene. Numero e URL presi dall'output di `gh api repos/Gasss23/Gas/pulls -X POST` (qui `gh pr` non c'è). Regola della notte (operatore, 29/11): niente merge, decide l'operatore. Revisore #898-R7 APPROVATO CON RISERVE.
2. Nessuna attivazione: il piano è acceso di default solo nei compiti in sottofondo; `GAS_SOTTOFONDO_PIANO=0` nel `.env` lo spegne.

---

## §1 SCOPE & ESITO FETTE

- **R7 fetta 5 — piano scritto dal modello (PR #426, contenuta qui)**: `FATTA` — f8df4ea, f0df5f9; revisore #888-R7 → #890-R7 → #892-R7 APPROVATO CON RISERVE.
- **Riserve BASSE del sottofondo (R7 fetta 4: R-853R7-1/2/3, V-1 bot #402; arresto del tetto duro indipendente dalla rete) e note della #426 (bot V-1/V-2, R-892R7-1/2)**: `FATTA` — 5be4d117, 5a3ce194; revisore #894-R7 → #897-R7 → #898-R7 APPROVATO CON RISERVE.
- **Riserve BASSE di R7 fetta 4 bis (giro di notte)**: `FATTA` in un'altra PR, #427 (fuori da questo handoff: ha il suo).
- **R-898R7-2 BASSA (preesistente: logging in `_termina_processo` se killpg fallisce)**: `DEFERITA — fuori dal diff, quasi irraggiungibile; in reports/stato_progetto.md`.

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |  13 +++++++
 gas.py                             |  86 ++++++++++++++++++++++++++++++++++++++++++--
 modules/gate/gate.py               |  15 ++++++++
 modules/sottofondo/__init__.py     | 379 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++-------------
 reports/bacheca.md                 |   2 ++
 reports/diff_sessione.md           |  22 ++++++------
 reports/handoff.md                 | n/d
 reports/piano_r7_fetta5.md         |  68 +++++++++++++++++++++++++++++++++++
 reports/roadmap.md                 |   2 +-
 reports/stato_progetto.md          |   7 ++--
 reports/ultimo_report.md           |  28 +++++++--------
 tests/test_unit_sottofondo.py      | 709 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
```

NB: regola «n/d» — il conteggio di `reports/handoff.md` non è misurabile mentre lo si scrive; tolta la riga di totale.

## §3 GIT LOG --ONELINE (sessione)

```
5a3ce194 fix(sottofondo): traccia dell'arresto di sicurezza anche in gas_debug.log, test isolati dal log vero
12ca1d5b chore(revisore): memoria review #898 — APPROVATO CON RISERVE
3d420182 chore(revisore): memoria review #897 — APPROVATO CON RISERVE
5be4d117 fix(sottofondo): riserve BASSE della R7 fetta 4 e della PR #426
e9b8e11f chore(revisore): memoria review #894 — APPROVATO CON RISERVE
ed6a6255 docs(fine-task): R7 fetta 5, report, handoff e stato del progetto (PR #426)
f0df5f9c fix(sottofondo): passi prima dell'errore nell'avviso di fallimento, ripiego dei visibili
291a6c56 chore(revisore): memoria review #892 — APPROVATO CON RISERVE
f8df4eae feat(sottofondo): R7 fetta 5, piano a passi scritto dal cervello forte
dcef6edc chore(revisore): memoria review #890 — APPROVATO CON RISERVE
f206f2b7 chore(revisore): memoria review #888 — APPROVATO CON RISERVE
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

Commit f8df4ea: review #888-R7 (primo giro) e #890-R7 (secondo giro, sul diff committato). Commit f0df5f9: review #892-R7. Commit 5be4d117: review #894-R7. Commit 5a3ce194: review #897-R7 (primo giro) e #898-R7 (secondo giro, sul diff committato). Verdetti integrali, incollati (tolta solo l'indentazione del passaggio fra agenti; nel #892-R7 un carattere U+2028 letterale è scritto come «[U+2028]»).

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

### Review #894-R7 (commit 5be4d117)

## VERDETTO: APPROVATO CON RISERVE

Review #894-R7 del diff staged sul ramo claude/r7-sottofondo-riserve, partito da ed6a6255: 5 file, +301/−18, sha256 del diff 5e3ef6a6…. Il diff staged non è cambiato dopo il commit della memoria.

Letture fatte, nell'ordine: CLAUDE.md (§5, §8, §9 e roadmap), le voci R7 fetta 4 e fetta 5 in reports/stato_progetto.md (righe 407 e 409), la memoria del revisore (#852/#853/#866/#867-R7 e #888/#890/#892-R7).

**Elementi del diff esaminati**
- `modules/sottofondo/__init__.py:136`: la durata massima non supera più `TETTO_TIMER_S` (30 giorni); un valore non finito torna al default. Rischio: il timer scatta prima della durata dichiarata (R-853R7-1). Esito: ok.
- `modules/sottofondo/__init__.py:1162`: il timer di sicurezza da 60 s si arma prima di `logging.warning`, di annulla e dell'avviso. La funzione di arresto è presa al momento dell'armo e il timer si toglie nel finally prima di `_termina_processo`. Rischio: processo appeso sull'avviso (DNS) o sul lock del log. Esito: ok.
  - Sonda reale in un processo separato (gruppo proprio, avviso e turno appesi): rc −15 in 3,08 s, compito «ko», il figlio `sleep` dello stesso gruppo è morto.
- `modules/sottofondo/__init__.py:1231`: nel ramo «già chiuso dal timer» il thread principale aspetta il timer per `ATTESA_AVVISO_DURO_S + 30` invece di uscire (R-853R7-2). Rischio: thread demone congelato a metà avviso. Esito: ok.
  - Sonda reale: il turno finisce a 2,3 s mentre l'avviso del timer è appeso; il principale aspetta e il timer di sicurezza chiude con rc −15 a 3,08 s.
  - Il test della finestra (`tests/test_unit_sottofondo.py:2130`) prende i mutanti «join tolto» e «gia_chiuso ignorato» (R-853R7-3).
- `modules/sottofondo/__init__.py:1097`: `os.write(2, …)` senza logging. Rischio: dove va davvero questa traccia. Esito: **riserva R-894R7-1**, vedi sotto.
- `modules/sottofondo/__init__.py:1036`: `_titolo` misura il titolo nella forma che vede Telegram e lo taglia con `tronca_visibile` (R-892R7-1). Esito: ok.
  - Fuzz di 30000 titoli con tag, U+FE0F, surrogati, «<», \r e \n: 0 sopra 80 caratteri resi, 0 cambi per i titoli già sotto il tetto.
  - La lettura a voce (`modules/sottofondo/__init__.py:1319`) resta su `_breve`, come voluto.
- `modules/sottofondo/__init__.py:634`: U+0338 aggiunto al ripiego di `_visibile` (R-892R7-2). Esito: ok. Confronto su tutti i code point (range(0x110000)) contro `rendi_visibili`: nessun punto in cui il ripiego è più lasco; è più stretto solo su \t e \n.
- `gas.py:5302`: niente piano con meno del 10% del tetto del forte rimasto, col conto illeggibile o con `_forte_senza_conto` (bot #426 V-1). Rischio: eccezione fuori dal try. Esito: ok. `_leggi_uso_claude_cli` e `_env_float` non sollevano, e chi lo chiama (`_prepara_piano`) ha comunque il suo try (§9).
- `modules/gate/gate.py:98` e `modules/gate/gate.py:796`: `SEGNA_PASSO_MAX = 6` al posto di 99, usato anche dal diario (`gas.py:2938`); il test `tests/test_unit_sottofondo.py:2200` lo tiene uguale a `PIANO_PASSI_MAX` (bot #426 V-2). Il cancello diventa più stretto, non più lasco. Esito: ok.
- Docstring di `_termina_processo` (V-1 bot #402): è vera. Il browser parte solo su Linux dentro bwrap con `--die-with-parent` (`modules/web/browser.py:350`); sul Mac è spento.

**Prove (su una copia dell'indice, venv della scratchpad)**
- Test pytest di sottofondo, gate e notte: 1285 passed; manutenzione e avvisa_operatore: 93 passed. Totale 1378, come dichiarato.
- Kernel: 1210 PASS, 0 FAIL.
- Nessun invisibile nelle righe aggiunte, `git diff --check` pulito, nessuno slicing `[-N:]`. Cap delle 10 iterazioni e `_get_window` non toccati.
- Mutanti ripetuti da me, tutti presi: join tolto, gia_chiuso ignorato, timer di sicurezza non tolto, timer non armato, funzione presa allo scatto, U+0338 tolto, join a ATTESA−30.

**Finding**
- **R-894R7-1 BASSA**: la riga di `_arresto_di_sicurezza` va sul fd 2, ma il processo del compito parte con `stderr=subprocess.DEVNULL` (`modules/sottofondo/__init__.py:960`).
  - In produzione l'arresto di sicurezza non lascia traccia: in gas_debug.log resta solo «durata massima raggiunta», il compito è «ko» e l'operatore non sa che l'avviso è rimasto appeso.
  - Nel giro di notte invece lo stderr va al log di launchd (StandardErrorPath).
  - Rimedio: scrivere la riga in gas_debug.log con `os.open(O_WRONLY|O_APPEND|O_CREAT)` più `os.write` (nessun lock di Python), oppure dichiararlo.
- **R-894R7-2 COSMETICA**, mutanti vivi sui bordi:
  - `tronca_visibile(titolo, 80)` dà 81 caratteri (per esempio «[U+200B]»+«x»×79) e non è preso: il titolo del test fatto di soli tag taglia sul confine sia a 79 sia a 80.
  - Margine con `>` al posto di `>=`.
  - `_forte_senza_conto` tolto: quasi equivalente, perché `run_turn` ferma comunque il forte.
  - `max(60.0, …)` → `max(0.0, …)`: il pavimento c'era già prima ed era già senza test.
- **R-894R7-3 COSMETICA**: il log «niente piano, tetto del cervello forte quasi finito» esce anche col conto illeggibile o con `_forte_senza_conto`; il testo è impreciso.

**Rischio escluso**
- Non ho verificato sul Mac dell'operatore (launchd, macOS) né con un vero DNS appeso o un vero Telegram: le sonde girano su Linux, con l'appeso simulato da `time.sleep`.
- Non ho verificato se il 10% di 4,60 USD basta davvero a coprire il compito dopo il piano: una sola chiamata a Opus può costare di più. Il margine è un'euristica, non una garanzia.

**Nota di processo**: `reports/stato_progetto.md` deve ancora segnare come chiuse R-853R7-1/2/3, R-892R7-1/2 e V-1 bot #402, e registrare le nuove R-894R7-1/2/3.

Memoria: riga `#894-R7` e una lezione (fd 2 verso /dev/null; test di taglio che deve cadere su un carattere normale) aggiunte in /home/user/Gas/.claude/agents/memoria_revisore.md e committate da sole con lo script (e9b8e11f). L'index staged è rimasto intatto.

### Review #897-R7 (primo giro sulle riserve #894-R7, diff poi corretto)

## VERDETTO: APPROVATO CON RISERVE

Review #897-R7. Ramo claude/r7-sottofondo-riserve, base 5be4d117. Diff staged di 3 file, +49/−12, sha256 80ddd6d2…; lo staging è rimasto intatto. Prima ho letto CLAUDE.md (§5, §8, §9), lo stato del progetto e la mia memoria. Nel diff non c'è slicing della storia, non c'è simulazione di tool, i guardrail non sono toccati e non ci sono caratteri invisibili (0 caratteri di categoria C).

**Elementi del diff esaminati**
- `modules/sottofondo/__init__.py:1091` — `LOG_KERNEL` punta alla cartella di gas.py, cioè la stessa di `_LOG_PATH` in gas.py, che è un file di contesto. Rischio esaminato: che il percorso finisca in una cartella diversa da quella del log del kernel. Esito: ok.
- `modules/sottofondo/__init__.py:1110` — os.open con O_APPEND|O_CREAT e permessi 0600, scrittura con os.write e chiusura in un finally, il tutto dentro un try. Rischi esaminati: cartella che manca, file non scrivibile, fd 2 chiuso. In tutti i casi l'errore viene preso e termina() parte lo stesso. Nessun lock di Python. Esito: ok. R-894R7-1 è chiusa.
- `modules/sottofondo/__init__.py:1103` — la riga di traccia (strftime + encode) ora viene costruita fuori dal try, mentre prima la codifica stava dentro. Rischio esaminato: un'eccezione lì salterebbe termina(). Esito: riserva R-897R7-2.
- `tests/test_unit_sottofondo.py:2021` — titolo «U+200B» + «x»×79: diventa 80 caratteri resi e finisce con «…». Esito: ok, il mutante tronca_visibile(…, 80) viene preso. R-894R7-2 è chiusa.
- `tests/test_unit_sottofondo.py:2118` — il test con `scrivi` e `log` iniettati controlla l'ordine (stderr, poi log, poi uscita) e la riga in coda al file. Esito: ok.
- `gas.py:5302` e `gas.py:5307` — la condizione è stata divisa in due rami. La logica resta equivalente: senza conto, conto illeggibile o tetto quasi finito si torna sempre "" senza chiamare il modello. Il comportamento è coperto da `tests/test_unit_sottofondo.py:2200`. Esito: ok. R-894R7-3 è chiusa.
- Contesto: `modules/manutenzione/__init__.py:44`, l'unico lettore del formato del log (_RIGA_TEMPI). Legge solo le righe INFO, quindi la mancanza dei millisecondi non lo tocca. Esito: ok.

**Prove eseguite** (su una copia dell'indice nella scratchpad, con il venv della scratchpad)
- Suite del sottofondo: 215 passed.
- Suite del kernel: 1210 PASS, 0 FAIL.
- Mutanti presi: taglio a 80, scrittura nel log tolta, scrittura su stderr tolta.
- Mutanti sopravvissuti:
  - percorso di default relativo («gas_debug.log» nella cartella di avvio): vedi R-897R7-1;
  - os.close tolto: irrilevante, il processo sta terminando.

**Finding**
- **R-897R7-1 BASSA** — Due test passano dal percorso di default e scrivono nel gas_debug.log VERO accanto a gas.py la riga d'allarme «sottofondo: avviso del tetto duro appeso: processo fermato dal timer di sicurezza».
  - I test sono `tests/test_unit_sottofondo.py:2050` (timer vero) e la chiamata a `tests/test_unit_sottofondo.py:2114`.
  - Provato sulla copia: 2 righe a ogni giro della suite.
  - Sul Mac la suite gira in ~/Gas, che è anche la cartella di lavoro di Gas: chi legge il log troverebbe arresti di sicurezza finti.
  - In più il collegamento log=None → LOG_KERNEL non è provato da nessun test: il mutante col percorso relativo sopravvive.
  - Correzione: in quei due test `monkeypatch.setattr(sf, "LOG_KERNEL", tmp_path / "gas_debug.log")` e controllo della riga nel file. Chiude entrambe le cose.
- **R-897R7-2 COSMETICA** — Alla riga `modules/sottofondo/__init__.py:1103` strftime ed encode stanno fuori dal try. Un'eccezione lì (orologio assurdo, in pratica irraggiungibile) salterebbe termina(), proprio nella funzione di ultima difesa. Correzione: mettere termina() in un finally, oppure costruire la riga dentro il try con un ripiego.
- **R-897R7-3 COSMETICA** — Il formato della riga non ha i «,mmm» di asctime: nessun lettore ne risente. Due note minori:
  - la traccia non porta l'id del compito;
  - lo stderr viene scritto prima del log: su una pipe piena bloccherebbe prima del log. Nel lancio reale (`avvia`) lo stderr è /dev/null.

**Rischio escluso** — Non ho verificato il comportamento reale sul Mac e sul VPS: un processo `gas.py sottofondo` davvero appeso sul DNS e una rotazione del log fatta da un altro processo nello stesso momento. Non si riproducono qui. Ho controllato solo per lettura che O_APPEND scrive sul file corrente e che il RotatingFileHandler resta indipendente.

**Memoria** — Ho aggiunto in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md` la riga contatore #897-R7 e 2 lezioni (default verso file di runtime nei test; finally nelle funzioni di ultima difesa). L'ho committata da sola con `scripts/commit_memoria_revisore.sh`: commit 3d420182, contiene solo quel file.

La cartella scratchpad/notte non è stata toccata. La copia di lavoro è in `/tmp/claude-0/-home-user-Gas/6b6665e9-5065-5edc-9b16-911004c2f355/scratchpad/idx897`, l'output del kernel in `/tmp/claude-0/-home-user-Gas/6b6665e9-5065-5edc-9b16-911004c2f355/scratchpad/kernel897.txt`.

### Review #898-R7 (secondo giro, diff committato in 5a3ce194)

## VERDETTO: APPROVATO CON RISERVE

Review #898-R7. Ramo `claude/r7-sottofondo-riserve`, con il diff staged sopra 3d420182 (3 file, +59/−13). Lo sha256 di `git diff --cached` è ae14a3d7023afbea3aa9e6de956eb99e3a4e434895cb07a905512c06603d3b9f. Prima di scrivere ho letto CLAUDE.md (§5, §8, §9), stato_progetto.md (solo le parti che servivano) e la mia memoria (le lezioni #888-#897 del sottofondo). gas.py è identico alla copia della #897 (l'ho confrontato con diff): cambiano solo il modulo e i test.

**Elementi del diff esaminati**
- `modules/sottofondo/__init__.py:1103` — la costruzione della riga (strftime + encode) è tornata dentro il try esterno, e ognuna delle due scritture ha il suo try. Rischio: una regressione della garanzia di uscita (R-897R7-2). Ho fatto una sonda con strftime che solleva: termina parte, il file di log non viene creato, nessuna eccezione esce. Esito: ok.
- `modules/sottofondo/__init__.py:1120` — `finally: termina()`. Rischio: uscita saltata su BaseException. Sonda: un KeyboardInterrupt sollevato da `scrivi` dà l'ordine ['fermo', 'KI uscito'], cioè termina parte e poi l'eccezione esce. Il mutante «finally → termina dopo il try» però sopravvive: con `except Exception: pass` le due forme si comportano in modo diverso solo per BaseException, e nessun test la prova. Esito: riserva cosmetica (R-898R7-1).
- `modules/sottofondo/__init__.py:1111` — `os.open(log or LOG_KERNEL, O_WRONLY|O_APPEND|O_CREAT, 0o600)`. Rischi: un percorso relativo e il file del log scritto insieme al gestore di logging. Il globale viene letto al momento della chiamata, quindi monkeypatch funziona. Con O_APPEND la scrittura va in coda anche col FileHandler aperto. Sonda: il file nuovo nasce con permessi 0o600 e una riga nel formato del log. Esito: ok.
- `tests/test_unit_sottofondo.py:2057` e `tests/test_unit_sottofondo.py:2096` — i due test che passano dal default ora reindirizzano LOG_KERNEL in tmp_path. Rischio: righe d'allarme finte nel gas_debug.log vero. Ho fatto 4 giri completi della suite sulla copia dell'indice: 0 righe «processo fermato dal timer» nel log della copia, e il log vero è rimasto a 4 per tutta la review. Esito: ok, R-897R7-1 chiusa.
- `tests/test_unit_sottofondo.py:2086` — il test col timer vero controlla che la riga arrivi in LOG_KERNEL. Prova il collegamento log=None → LOG_KERNEL: il mutante «default relativo» e il mutante «log ignorato» ora vengono presi. Non c'è race: `fermato` scatta in termina, dopo le scritture. Esito: ok.
- `tests/test_unit_sottofondo.py:2148` — fissa la costante LOG_KERNEL su `parents[2]`, cioè la cartella di gas.py, uguale a `_LOG_PATH` (gas.py:62). Il mutante parents[1] viene preso. Esito: ok.
- `gas.py:5302` — il motivo «conto illeggibile» è separato da «tetto quasi finito». La condizione è equivalente a prima e non c'è slicing della history (lo swap della storia è preesistente). Esito: ok.

**Verifiche eseguite** (su una copia dell'indice nella scratchpad, con il venv che ha openai; la cartella notte non è stata toccata)
- `tests/test_unit_sottofondo.py`: 215 passed, 4 giri.
- `tests/test_unit_kernel.py`: 1210 PASS, 0 FAIL.
- Mutanti presi: 6 su 8 (default relativo, log ignorato, parents[1], niente scrittura nel log, niente stderr, termina prima delle scritture).
- Mutanti vivi: 2 («finally → dopo», «senza os.close»). Il secondo era già noto dalla #897 ed è trascurabile: un solo fd perso, in un processo che sta per morire.
- Wall of Shame (CLAUDE.md §5): niente slicing e niente simulazione di tool. Cap e guardrail non toccati.

**Finding**
- **R-898R7-1 COSMETICA**: nessun test prova la garanzia del finally (R-897R7-2), e il mutante che la toglie sopravvive. Basterebbe un caso con `scrivi` che solleva KeyboardInterrupt, controllando che termina sia chiamato e che l'eccezione esca.
- **R-898R7-2 BASSA, preesistente e fuori dal diff**: `modules/sottofondo/__init__.py:1082`. Se killpg fallisce, `_termina_processo` chiama `logging.warning` prima di `os._exit(1)`. Lo fa proprio sul percorso dell'arresto di sicurezza, dove il lock del gestore del log può tenerlo il thread appeso: la cosa che la docstring di `_arresto_di_sicurezza` dice di evitare. In pratica è quasi irraggiungibile, perché killpg sul proprio gruppo con sé stessi dentro non fallisce. Il rimedio sarebbe un `os.write(2, …)` al posto del logging. Non blocca il merge.
- R-897R7-3 (niente millisecondi) resta come dichiarata: nessun lettore la usa.

**Rischio escluso**: non ho verificato il comportamento reale sul Mac o sulla VPS di un processo di sottofondo con lo stderr su /dev/null e un thread davvero appeso sul lock del log. In dev non si riproduce senza il lancio vero con `avvia` e con la rete bloccata: la traccia nel log è provata solo con un timer vero dentro pytest. Non ho riletto per intero le 990 righe di stato_progetto.md (solo le parti R7, per la disciplina token del §11).

Memoria: ho aggiunto la riga `#898-R7` e una lezione a `/home/user/Gas/.claude/agents/memoria_revisore.md`, committate con `scripts/commit_memoria_revisore.sh` (commit 12ca1d5b, solo quel file). L'index staged dei 3 file è intatto.

## §5 DELTA TEST DEL MOTORE

- `tests/test_unit_sottofondo.py`: 137 alla base 4c6b658 → 206 (f0df5f9, PR #426) → 215 (5a3ce194). Con `tests/test_unit_gate.py`: `969 passed` alla base → `1038 passed` (f0df5f9) → `1047 passed` (5be4d117).
- sottofondo + gate + manutenzione + avvisa_operatore + notte: `1378 passed` su 5be4d117.
- `tests/test_unit_kernel.py` (script): `=== RIEPILOGO: 1210 PASS, 0 FAIL ===` (invariato; rieseguito dal revisore anche su 5a3ce194).
- Tutte le altre suite pytest verdi tranne `tests/test_unit_web_browser.py`: 34 rossi identici anche su origin/main in questo container (bwrap assente), fuori scope.

## §6 STATO CI

`gh run list` non è disponibile qui (solo `gh api`): check-run lette con `gh api repos/Gasss23/Gas/commits/<sha>/check-runs`.

- Commit della PR #426 (f206f2b7 … ed6a6255): sulla testa ed6a6255 unit-suite, handoff-check e verifica-bot success (gli SHA intermedi sono nell'handoff della #426).
- e9b8e11f: nessuna run su questo SHA (pushato insieme a 5be4d117).
- 5be4d117: unit-suite success, handoff-check success.
- 3d420182, 12ca1d5b: nessuna run su questi SHA (pushati insieme a 5a3ce194).
- 5a3ce194: handoff-check success; unit-suite in_progress alla scrittura; esito/verifica/smista skipped (etichetta `verifica` non ancora messa).
- Commit di fine-task con questo handoff: run non ancora disponibile alla scrittura dell'handoff.

## §7 RISERVE APERTE

- **R-898R7-2 BASSA** (preesistente, fuori dal diff): se killpg fallisce, `_termina_processo` usa logging, che il thread appeso può tenere bloccato (quasi irraggiungibile).
- COSMETICHE: R-897R7-3 (riga di traccia senza millisecondi né id del compito), R-898R7-1 (nessun test della garanzia del finally con KeyboardInterrupt), R-894R7-2 in parte (margine `>`/`>=` e pavimento dei 60 s senza test).
- **R-888R7-4 BASSA** (dichiarata, = verifica esterna #426 V-2): a finestra contaminata una pagina può far segnare «fatto» un passo.
- **R-888R7-5 COSMETICA** (dichiarata): costo di almeno una chiamata in più al forte; pin nel piano; avvisi coi passi di un piano già salvato anche col piano spento.
- Chiuse: R-888R7-1 MEDIA, R-888R7-2/3, R-890R7-1/2, R-892R7-1/2, bot #426 V-1/V-2/V-3, R-853R7-1/2/3, V-1 bot #402, R-894R7-1/3, R-897R7-1/2.
- Riportata in `reports/stato_progetto.md` dall'handoff della #414 (regola 3): verifica esterna #414 V-4 COSMETICA.

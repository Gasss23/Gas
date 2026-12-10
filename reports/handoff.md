# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-10 — R-412-1: parole vuote nella ricerca della memoria (sotto-chat di M1). Ramo `claude/fts-stopword` da main 7c5b2700.

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #458 (https://github.com/Gasss23/Gas/pull/458). Numero e URL presi dalla risposta JSON di `gh api -X POST repos/Gasss23/Gas/pulls`, perché GraphQL non è disponibile in questa sessione. Il merge lo fa M1, secondo la regola di CLAUDE.md §10.

---

## §1 SCOPE & ESITO FETTE

Scope dato da M1: una voce della roadmap fuori da R6 e R9, non di sicurezza, senza decisioni dell'operatore. Scelta: R-412-1 BASSA, figlia di R-fts-1 (`reports/stato_storico.md:1422`).
- **Fetta 1 — Parole vuote fuori dalla ricerca e dal tetto**: `FATTA`.
- **Fetta 2 — Sigle maiuscole tenute (R-940-1, R-941-1) ed elisioni (R-940-2)**: `FATTA` nello stesso diff, prima del commit.

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |  5 +++++
 gas.py                             |  2 +-
 modules/memory/store.py            | 31 +++++++++++++++++++++++++++----
 reports/diff_sessione.md           | 14 ++++++--------
 reports/handoff.md                 | n/d
 reports/roadmap.md                 |  2 +-
 reports/stato_progetto.md          |  1 +
 reports/ultimo_report.md           | 24 +++++++++++-------------
 tests/test_unit_kernel.py          | 28 ++++++++++++++++++++++++++++
```

NB: regola «n/d»: il conteggio di `reports/handoff.md` non si può misurare mentre il file si sta scrivendo. Per questo la sua riga dice `n/d` e la riga del totale è tolta. Gli altri conteggi vengono da `git -c core.quotePath=false diff --cached --stat=400 7c5b270090bafb307b1f85891a9dc59e45c84438`, lanciato coi report in stage.

## §3 GIT LOG --ONELINE (sessione)

```
08f6da8b fix(memoria): R-412-1 — le parole vuote non entrano nella ricerca FTS né consumano il tetto di 12; le sigle maiuscole restano
609b00cb chore(revisore): memoria review #942 — APPROVATO
38403d76 chore(revisore): memoria review #941 — APPROVATO CON RISERVE
11b5839c chore(revisore): memoria review #940 — APPROVATO CON RISERVE
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

Tre verdetti sullo stesso diff man mano corretto, incollati integrali (`.claude/agents/revisore.md`): #940-FTS (diff e2f5aad7), #941-FTS (diff b9cb8599), #942-FTS (diff 062b031f, quello del commit `08f6da8b`).

### Review #940-FTS

## VERDETTO: APPROVATO CON RISERVE

Review #940-FTS: diff staged su `claude/fts-stopword` sopra 7c5b2700. Sono 2 file, +29/−2. Lo sha256 del diff è `e2f5aad7…`, uguale a quello dichiarato, e lo staging non è cambiato dopo il commit della memoria. Prima della review ho letto CLAUDE.md, stato_progetto.md, la memoria del revisore e la riga R-412-1 in `reports/stato_storico.md:1422`.

**Elementi del diff esaminati**
- `modules/memory/store.py:597` — `FTS_PAROLE_VUOTE` contiene 68 parole, tutte in minuscolo. Il tokenizzatore fa `.lower()` prima del confronto, quindi il confronto esatto funziona. Rischio esaminato: parole vuote che coincidono con sigle o nomi. Esito: riserva R-940-1.
- `modules/memory/store.py:607` — `_token_fts` toglie le parole vuote PRIMA di accorciare, togliere i doppioni e applicare il tetto di 12. Se la query è fatta solo di parole vuote ripiega su quelle (`piene or token`), quindi non restituisce mai "" per una query che prima ne dava una. Rischio esaminato: query che restano a vuoto e tetto applicato nell'ordine sbagliato. Esito: ok.
- `tests/test_unit_kernel.py:7444` — T95b copre il filtro, il ripiego, il tetto contato solo sulle parole piene e il percorso OR della conoscenza. Ho provato 3 mutazioni in processo (niente filtro, niente ripiego, filtro dopo il tetto): T95b fallisce in tutte e 3. Esito: ok.
- Contesto: `modules/memory/store.py:1175` (`_fts_match`, AND) e `gas.py:5178` (`_knowledge_fts_match`, OR, token di almeno 3 caratteri) sono gli unici due chiamanti. Esito: ok.

**Prove su SQLite FTS5 vero (vecchio contro nuovo)**
- Diario (AND): togliere un termine non perde mai righe, cambia solo l'ordine e il taglio a LIMIT. Nessuna riga persa su «corso AI», «vitamina E», «Fiat Uno», «Chi Wang», «cliente LE». «il contratto di Gialli» passa da 0 a 1 risultato, che è il miglioramento cercato.
- Query lunghe nel diario: ora mettono in AND più parole piene, quindi possono restringere i risultati dove prima no. È la scelta voluta da R-412-1, la accetto.

**Riserve (entrambe BASSA)**
- **R-940-1** — Le sigle uguali a parole vuote (AI, SUI, DAI, DEI, UNO, LE, MI) smettono di filtrare. Il caso «AI» del brief:
  - nel diario non si perdono righe, ma «corso AI» passa da 1 risultato a 10; il rumore entra nel LIMIT e il termine smette di pesare nell'ordinamento;
  - nella conoscenza «ai» era già escluso dal limite dei 3 caratteri;
  - in OR invece si perdono risultati veri: «prezzo SUI e DAI» diventa solo `"prezzo"*`, e i blocchi che parlano solo di SUI o DAI spariscono.
  - Rimedio economico: non trattare come parola vuota un token scritto tutto maiuscolo nella query originale.
- **R-940-2** — Le elisioni («dell'», «nell'», «all'», «sull'», «l'», «c'») e la congiunzione «se» non sono nell'elenco. Esempio: `"dell"*` resta in AND e occupa un posto del tetto, come mostra la sonda su «contratto dell'avvocato».

**Cosa non ho verificato**
- Suite del kernel non rilanciata, come chiesto: ho letto il file del brief (`=== RIEPILOGO: 1226 PASS, 0 FAIL ===`, `exit=0`, T95b PASS alla riga 1236).
- Ricerca semantica e ripiego substring di `ricorda`: non toccati dal diff, quindi non provati.
- Comportamento su VPS o Mac con dati reali non riprodotto: le sonde girano su un DB sintetico nello scratchpad.

Guardrail: nessuno slicing della history, nessuna simulazione di tool, cap di iterazioni e `_get_window` intatti. La funzione è pura e non aggiunge nuovi punti di crash.

Nota: `.claude/.review_ok` è un marcatore residuo con un altro sha (`a0702f5b…`), quindi non apre il gate per questo diff. Va rigenerato con `bash scripts/segna_review_ok.sh`.

Memoria: ho aggiunto la riga contatore #940-FTS e una lezione (AND contro OR per gli elenchi di parole vuote) in `/home/user/Gas/.claude/agents/memoria_revisore.md`, committate da sole con lo script (commit 11b5839c).

File delle sonde: `/tmp/claude-0/s/783638956785/scratchpad/sonda940/sonda.py`, `/tmp/claude-0/s/783638956785/scratchpad/sonda940/sonda2.py`, `/tmp/claude-0/s/783638956785/scratchpad/sonda940/mut.py`.

### Review #941-FTS

## VERDETTO: APPROVATO CON RISERVE

Review #941-FTS: rivedo il diff staged su `claude/fts-stopword` sopra 7c5b2700 dopo la correzione di R-940-1 e R-940-2. Sono 3 file, +44/−5, e lo sha256 `b9cb8599…` è quello dichiarato. Lo staging non è cambiato dopo il commit della memoria.

**Elementi del diff esaminati**
- `modules/memory/store.py:615`: un token scritto tutto in maiuscolo non viene mai trattato come parola vuota. Rischio esaminato: falsi positivi. Esito: riserva R-941-1.
- `modules/memory/store.py:618`: il minuscolo ora si fa dentro `_token_fts`, prima del taglio e del controllo dei doppioni. Esito: ok.
  - T95 usa solo input ASCII minuscoli, quindi non cambia nulla (PASS alla riga 1233 del file della suite).
  - «AI ai» dà un solo `"ai"`.
  - Il ripiego «solo parole vuote» mette in minuscolo i token originali.
- `modules/memory/store.py:1179` e `gas.py:5178`: i due chiamanti non fanno più `.lower()`. Sono gli unici usi di `_token_fts`, e nessun test lo chiama direttamente. Rischio esaminato: tokenizzazione diversa. Esito: ok.
  - Su 200.000 stringhe Unicode senza parole vuote il risultato è identico al vecchio, salvo due casi:
    - «İ» (U+0130): prima veniva spezzata in «i» + resto, ora no, ed è un miglioramento.
    - Il sigma greco finale: irrilevante per l'italiano.
  - Con FTS5 vero, «İstanbul» trova la riga e `x"y OR NEAR(` non dà errori di sintassi.
- `modules/memory/store.py:605` e `tests/test_unit_kernel.py:7457`: elisioni e «se» aggiunte all'elenco; T95c copre sigla, elisioni e minuscolo. Esito: ok.

**Riserva R-941-1 (BASSA)**
Anche una sola lettera maiuscola conta come sigla, quindi le maiuscole a inizio frase tornano nella ricerca:
- «È arrivato…» dà `"è"*`;
- «L'agenzia…» dà `"l"*`;
- lo stesso per «E poi…», «A Mario…», «C'è…»;
- una query tutta in maiuscolo («CONTRATTO DI MARIO E LA FATTURA») tiene tutte le parole vuote.

Nel diario le parole sono in AND, quindi queste tornano a restringere i risultati. Rimedio: applicare l'eccezione solo ai token di almeno 2 caratteri. In AND togliere una lettera non fa perdere righe, e la ricerca nella conoscenza scarta comunque i token sotto i 3 caratteri.

**Cosa non ho verificato**
- Suite non rilanciata, come chiesto: ho letto il file `/tmp/claude-0/s/783638956785/scratchpad/kernel_fts2.txt`, che riporta 1227 PASS, 0 FAIL, exit=0, con T95, T95b e T95c PASS.
- Comportamento con dati reali sul Mac o sul VPS: non provato, le sonde girano su un DB sintetico.

Guardrail: nessuno slicing della history, nessuna simulazione di tool, cap e `_get_window` intatti, nessun nuovo punto di crash.

Memoria: in `/home/user/Gas/.claude/agents/memoria_revisore.md` ho aggiunto la riga contatore #941-FTS e una lezione: `isupper()` è vero anche per «È», «E» e «L'». Le ho committate da sole (38403d76).

Sonde nello scratchpad: `/tmp/claude-0/s/783638956785/scratchpad/sonda940/sonda3.py`, `/tmp/claude-0/s/783638956785/scratchpad/sonda940/sonda3b.py`, `/tmp/claude-0/s/783638956785/scratchpad/sonda940/sonda4.py`.

### Review #942-FTS

## VERDETTO: APPROVATO

Review #942-FTS: ho ricontrollato la correzione di R-941-1 nel diff staged su `claude/fts-stopword` (base 7c5b2700): 3 file, +56/−5, sha256 `062b031f…` come dichiarato, staging non toccato dal commit della memoria. R-941-1 è chiusa. Nessuna riserva aperta.

**Elementi del diff esaminati**
- `modules/memory/store.py:617` — `urlato` è vero quando tutti i token sono maiuscoli. Le cifre non contano come maiuscole, quindi «AI 2026» non è urlato e tiene "ai". Una lista vuota dà False. Esito: ok.
- `modules/memory/store.py:619` — l'eccezione «sigla» vale solo per token di almeno 2 caratteri tutti maiuscoli, in una ricerca non urlata. Esito: ok.
  - «È arrivato il Contratto. L'agenzia E poi» → "arrivato" "contratto" "agenzia" "poi".
  - «AI» da solo e «SUI DAI» → li recupera il ripiego «solo parole vuote».
  - «AI marketing» → "ai" "marketing".
- `tests/test_unit_kernel.py:7463` — T95c copre le maiuscole a inizio frase e il testo urlato. Ho provato due mutazioni: senza il limite dei 2 caratteri e senza `urlato`. T95c fallisce in entrambi i casi. Le righe doppie che vedevo nel diff venivano dalla mia stampa: nel file `_q95f` compare una volta sola. Esito: ok.
- Minuscolo dentro `_token_fts` e chiamanti senza `.lower()` (`modules/memory/store.py:1181`, `gas.py:5178`): rispetto alla #941 non è cambiato nulla, valgono le prove già fatte. Esito: ok.

**Limiti accettati, non riserve**
- In una ricerca urlata le sigle cadono. «PREZZO SUI» nella conoscenza diventa solo "prezzo", quindi si perdono i blocchi che parlano solo di SUI. Nel diario non si perdono righe, perché lì le parole sono in AND.
- Un «DI» maiuscolo dentro un testo misto viene preso per sigla. È un caso raro.

**Cosa non ho verificato**
- Suite non rilanciata, come chiesto: ho letto `/tmp/claude-0/s/783638956785/scratchpad/kernel_fts3.txt` (1227 PASS, 0 FAIL, exit=0; T95, T95b e T95c PASS).
- Comportamento con dati reali sul Mac o sul VPS: non provato.

Guardrail intatti: niente slicing della cronologia, niente output di tool simulato, cap e `_get_window` invariati, nessun nuovo punto di crash.

Memoria: ho aggiunto la riga #942-FTS in `/home/user/Gas/.claude/agents/memoria_revisore.md`, committata da sola (609b00cb). Sonde e mutazioni sono in `/tmp/claude-0/s/783638956785/scratchpad/sonda940/mut3.py`. Il marcatore va creato con `bash scripts/segna_review_ok.sh` su questo diff (062b031f).

## §5 DELTA TEST DEL MOTORE

`tests/test_unit_kernel.py`: da 1225 a 1227 PASS (T95b, T95c nuovi). Riepilogo reale, eseguito sul diff committato:

```
=== RIEPILOGO: 1227 PASS, 0 FAIL ===
```

Nessun FAIL.

## §6 STATO CI

Run del ramo al momento della scrittura (`gh api …/actions/runs?branch=claude/fts-stopword`):

```
48532291632	verifica-bot	completed/skipped	08f6da8b
48532284861	CI	in_progress/null	08f6da8b
```

Mappatura commit → run:
- `08f6da8b` (commit del motore, testa del primo push fatto per aprire la PR prima dei report): le run elencate qui sopra. Il job `handoff-check` non può passare, perché l'handoff non era ancora nel diff.
- `609b00cb` `38403d76` `11b5839c` (memoria del revisore): nessuna run su questi SHA, perché sono stati pushati insieme alla testa.
- commit di fine-task (questo file): run non ancora disponibile alla scrittura dell'handoff.

## §7 RISERVE APERTE

- Nessuna: la review #942-FTS è APPROVATO. R-940-1, R-940-2 e R-941-1 sono chiuse nello stesso diff.
- Limiti accettati dalla #942, che non sono riserve: in una ricerca tutta maiuscola le sigle cadono («PREZZO SUI» nella conoscenza diventa solo «prezzo»); un «DI» maiuscolo dentro un testo misto viene preso per sigla.

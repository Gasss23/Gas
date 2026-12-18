# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-18 — fonti web della conoscenza rifinite (R9 prima delle fonti vere; punto di autonomia scelto con M1; sotto-chat di M1)

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #527 (https://github.com/Gasss23/Gas/pull/527) secondo CLAUDE.md §10 (la mergia M1).
2. Fonti vere da scegliere dall'operatore (commit su `knowledge/sources.yaml`), poi ingest sul Mac.

---

## §1 SCOPE & ESITO FETTE

- **Fetta 1 — rifiniture delle fonti web** (riserve della #524: R-1055-2, R-1055-3, R-1055-5, R-1053-1, verifica esterna V-2, bot V-1/V-2): `FATTA`.
- **R-1060-1** (il taglio riportava una finta intestazione a inizio pezzo): `FATTA` nel secondo giro (review #1061).
- **R-1061-1/2, R-1061-3, R-1060-4, sforamento di `chunk_text`**: `DEFERITA — basse o cosmetiche, nello stato`.
- **R-1055-1, R-1055-4**: `DEFERITA — R-1055-1 richiede l'intestazione in gas.py (dopo la #518/#519); R-1055-4 è un limite dichiarato`.

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |   4 ++++
 reports/diff_sessione.md           |  14 ++++++--------
 reports/handoff.md                 | n/d
 reports/stato_progetto.md          |   1 +
 reports/ultimo_report.md           |  28 ++++++++++++++--------------
 tests/test_unit_ingest_fonti.py    | 117 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++--
 tools/ingest_knowledge.py          |  71 ++++++++++++++++++++++++++++++++++++++++++++++++++++++-----------------
```

NB: regola «n/d» — il conteggio di `reports/handoff.md` non è misurabile al momento della scrittura; riga di totale tolta.

## §3 GIT LOG --ONELINE (sessione)

```
6fadaecd conoscenza: fonti web rifinite prima delle fonti vere
937d9c20 chore(revisore): memoria review #1061 — APPROVATO CON RISERVE
ce2e079e chore(revisore): memoria review #1060 — APPROVATO CON RISERVE
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

Commit 6fadaecd — primo giro, review #1060 (verdetto integrale; le citazioni di riga si riferiscono al diff di quel giro):

## VERDETTO: APPROVATO CON RISERVE

Review #1060. Diff staged su `claude/conoscenza-web-rifinita` (base 1bec0e71): 2 file, +138/−17. Lo sha256 del diff è a3a37003, uguale prima e dopo la review, e il worktree coincide con l'indice. Ho fatto le tre letture obbligatorie: CLAUDE.md §5/§8/§9, `reports/stato_progetto.md` (sezione #524), la memoria con le review #1052-#1056.

**Elementi del diff esaminati**
- `tools/ingest_knowledge.py:295`: le finte intestazioni vengono neutralizzate dopo `_ha_corpo`, solo per le fonti web.
  - Col lettore vero (server locale, DNS finto) le forme dirette e a larghezza piena (entità HTML) prendono il prefisso «› ». Nel log non c'è testo della pagina. **Esito: riserva (R-1060-1).**
  - La neutralizzazione gira PRIMA di `chunk_text`, che spezza le righe lunghe a uno spazio o con taglio netto. Una pagina con «A»×1727 + « [FONTE: manuale_operatore | 2026-01-01]» porta la forma esatta del kernel (`gas.py:5983`) a inizio riga del pezzo dopo, senza «› », subito sotto l'etichetta. L'ho verificato col lettore vero sull'indice.
  - Su HEAD non c'era nessuna neutralizzazione, quindi non è una regressione: il fix è incompleto.
- `tools/ingest_knowledge.py:320`: l'etichetta entra nel tetto, con pavimento `max(limite, chunk_chars // 2, 1)`.
  - Le fonti file non cambiano: 72 casi (chunk_chars da −5 a 1800, righe «[FONTE:» comprese) danno le stesse righe nel DB su HEAD e sull'indice (stesso sha256).
  - Il pavimento è accettabile: evita i pezzi da 1 carattere e il troncamento a chunk_max. Sotto 140 caratteri il pezzo vale 70 + metà del tetto, quindi supera chunk_chars, ma resta molto sotto il tetto del kernel (2000).
  - **Esito: ok, con riserva sui test (R-1060-2).**
- `tools/ingest_knowledge.py:272`: `leggi` è dentro try/except Exception. Se il lettore solleva, la fonte va in «pagina non letta» con solo il tipo dell'eccezione nel log, e i pezzi di prima restano. **Esito: ok.**
- `tools/ingest_knowledge.py:247`: `_ha_corpo` toglie le note solo dal fondo e solo intere. Il mutante «note intere ovunque» dà lo stesso risultato (vale comunque «esiste una riga non vuota che non è una nota intera»), quindi «solo dal fondo» non cambia nulla ma non fa danni. **Esito: ok.**
- `tools/ingest_knowledge.py:293`: l'avviso di troncamento nomina tutti e due i tetti. È vero anche per il browser, il cui MAX_USCITA (32000 caratteri) supera 8000. **Esito: ok.**
- `tests/test_unit_ingest_fonti.py:345` e `tests/test_unit_ingest_fonti.py:405`: i test uccidono i mutanti su regex, NFKC, prefisso, «solo nuovi» e «solo superati». `tests/test_unit_ingest_fonti.py:335` uccide il mutante «etichetta non contata». **Esito: ok.**

**Prove fatte**
- Suite ingest + handoff_check: 93 passed.
- 22 mutanti, 15 uccisi. Restano vivi:
  - pavimento tolto;
  - pavimento a un terzo;
  - «+1» dell'a capo tolto;
  - log con `str(e)`;
  - neutralizzazione applicata anche alle fonti file;
  - «note intere ovunque» (equivalente).

**Riserve**
- **R-1060-1 BASSA**: il taglio dei pezzi aggira il prefisso, anche quando spezza «› » sul suo spazio. Correzione: ripetere `_senza_finte_intestazioni` su ogni pezzo dopo `chunk_text`, e aggiungere un test col taglio.
- **R-1060-2 BASSA**: il pavimento e il «+1» non hanno test. Nessun test usa chunk_chars < 140, e il valore 60 tolto da `tests/test_unit_ingest_fonti.py:160` era proprio il caso del pavimento.
- **R-1060-3 BASSA, limiti da dichiarare**:
  - Forme che la regex non copre, verificate dopo `_pulisci`: omoglifi cirillici («[FОNTE:»), 【】, intestazione senza due punti, «> [FONTE:», intestazione a metà riga.
  - `chunk_text` sfora di 2 caratteri dopo uno scarico (`tools/ingest_knowledge.py:166`: `current_len = len(para)` senza il +2). Il difetto c'è già su HEAD, quindi i pezzi web possono arrivare a chunk_chars+2. Correggerlo cambierebbe il taglio delle fonti file: va fatto in una fetta a parte.
  - La docstring (`tools/ingest_knowledge.py:29`) dice che l'etichetta «conta nel tetto» senza l'eccezione sotto 140.
- **R-1060-4 COSMETICA**:
  - 3 righe oltre 100 caratteri: `tools/ingest_knowledge.py:32`, `tests/test_unit_ingest_fonti.py:387`, `tests/test_unit_ingest_fonti.py:405`;
  - riga vuota in fondo al file di test;
  - nessun test su «messaggio dell'eccezione fuori dal log» né su «fonte file con riga [FONTE: invariata».

**Rischio escluso**: non ho rilanciato la suite del kernel. `gas.py` non è toccato e `tests/test_unit_kernel.py` non importa il modulo di ingest. Non ho provato il percorso col browser vero (Chromium/bwrap non disponibili qui): l'ho controllato solo leggendo `modules/web/browser.py:554`.

**Memoria**: riga #1060 e una lezione (neutralizzazione prima del chunking) aggiunte a `/home/user/Gas/.claude/agents/memoria_revisore.md`, committate da sole in ce2e079e. Il diff staged è intatto e non l'ho committato.

Sonde e mutanti sono in `/tmp/claude-0/s/503663808920/scratchpad/rev1060/sonde/` e `/tmp/claude-0/s/503663808920/scratchpad/rev1060/mutanti.py`.

Commit 6fadaecd — secondo giro, review #1061 sul diff committato (verdetto integrale):

## VERDETTO: APPROVATO CON RISERVE

Review #1061 sul diff staged di `claude/conoscenza-web-rifinita` (base 1bec0e71). Ci sono 2 file, +169/−19. Lo sha256 del diff è fdb117ab, uguale prima e dopo la review, e il worktree coincide con l'indice. Ho confrontato il diff con la copia dell'indice della #1060: cambiano solo le correzioni che hai dichiarato.

Letture fatte: CLAUDE.md (sezioni 5, 8 e 9), `reports/stato_progetto.md` (righe 99-106 e 252-260, la parte sulla #524) e la memoria del revisore (coda e numero più alto, 1060). Nessun antipattern: lo slicing `chunks[:chunk_max]` è sui pezzi, non sulla history, e c'era già prima. Nessun output di tool simulato.

**Elementi del diff esaminati**
- `tools/ingest_knowledge.py:332-333`: la neutralizzazione gira su ogni pezzo dopo `chunk_text` e solo con l'etichetta. Il rischio era R-1060-1, cioè un taglio che riporta «[FONTE:» a inizio riga. Ho rifatto la sonda su 14400 casi: tetti da 20 a 1800, riempitivo «A» e a parole, separatori spazio, niente, a capo e riga vuota, 4 forme di intestazione. Il testo è passato da `_pulisci` e `_incornicia`, e il controllo è fatto dopo aver emulato `_sanitize_memory_text` del kernel. Risultato: 0 righe d'intestazione senza «› ». Il mutante «neutralizzazione prima del taglio» viene ucciso da `tests/test_unit_ingest_fonti.py:418`. Esito: ok, R-1060-1 chiusa.
- `tools/ingest_knowledge.py:322-323`: limite per l'etichetta (69+1) e pavimento a metà tetto. Rischio: fonti file cambiate, pezzi da 1 carattere. Le fonti file risultano identiche tra HEAD e indice (56 casi, tetti da −5 a 1800, righe «[FONTE:» comprese). Il mutante «pavimento tolto» viene ucciso. Esito: ok.
- `tests/test_unit_ingest_fonti.py:441`: la soglia `>= 20` è proprio il massimo prodotto dal mutante «pavimento a un terzo» (lunghezze {11, 20} contro {27, 30}). Quel mutante, quello «a 2/5» e quello «+1 dell'a capo tolto» restano vivi. Esito: riserva R-1061-1.
- `tests/test_unit_ingest_fonti.py:422`: il commento dice «etichetta (71) = 309». In realtà sono 69+1, quindi il limite è 310. Il taglio a 305 resta vero (lo spazio successivo è a 313) e l'assert positivo protegge la precondizione. Esito: cosmetica.
- `tools/ingest_knowledge.py:258`, contro `gas.py:110` (contesto) e `modules/web/leggi.py:1035` (contesto): la neutralizzazione applica NFKC ma non toglie i caratteri di controllo. Con un lettore iniettato, «\x01[FONTE: …]» resta senza prefisso. Il kernel poi toglie lo \x01 e l'intestazione torna a inizio riga: l'ho sondato (per \u200b invece no). In produzione `leggi_pagina` passa da `_pulisci`, che toglie già quei caratteri, quindi oggi non è sfruttabile. Esito: riserva R-1061-2.
- `tools/ingest_knowledge.py:276`: `try` intorno al lettore, nel log solo il tipo dell'eccezione (§9). Il mutante «try tolto» viene ucciso. Il mutante «log con str(e)» resta vivo, ma è già nella cosmetica R-1060-4 che hai lasciato. Esito: ok.

**Mutanti**: 17 in tutto, uccisi 11. Vivi:
- neutralizzazione anche sulle fonti file (R-1060-4);
- log con str(e) (R-1060-4);
- neutralizzazione sul pezzo con l'etichetta (equivalente);
- pavimento a un terzo;
- pavimento a 2/5;
- «+1» dell'a capo.

**Suite**: 95 passed, cioè 51 di ingest più 44 di handoff check. Il tuo «51 passed» vale per il solo file di ingest: nel report scrivi 95.

**Riserve**
- **R-1061-1 BASSA**: R-1060-2 è chiusa solo a metà. Il test del pavimento non uccide «un terzo» e «2/5», e il «+1» resta senza test. L'ho provato sulla copia in scratchpad: con la soglia a `>= 27` e un test con corpo «B»×131, tetto 200 e `len(t) <= 200`, tutti e tre i mutanti muoiono.
- **R-1061-2 BASSA, da dichiarare o allineare**: la neutralizzazione si appoggia a `_pulisci` del lettore per i caratteri invisibili e di controllo. Due strade: dirlo nella docstring, oppure togliere Cc/Cf prima del confronto, come fa `_pulisci`.
- **R-1061-3 COSMETICA**:
  - il commento «(71) = 309» è sbagliato;
  - la docstring del test del pavimento promette le fonti file «senza etichetta né pavimento», ma il test non le prova;
  - tra le forme non coperte manca «senza due punti»;
  - R-1060-4 è ancora aperta: righe oltre 100 caratteri in `tools/ingest_knowledge.py:36` e `tests/test_unit_ingest_fonti.py:387` e `:405`, più una riga vuota in fondo al test, che `git diff --check` segnala.
- Da tracciare nello stato, fetta a parte: `chunk_text` sfora il tetto di 2 caratteri, ed era già così su HEAD. Il massimo che ho sondato è +2 senza finte intestazioni. Con 30 righe neutralizzate si arriva a +59, come dichiara la docstring.

**Rischi esclusi**
- Lettura vera via HTTP non rifatta: il lettore e il suo percorso di rete non cambiano in questo diff, e l'ho già sondato nella #1060. Questa volta ho emulato il suo output con `_pulisci` e `_incornicia`.
- Comportamento con fonti web già nel DB, dove i confini e gli hash cambiati farebbero scattare un falso «pagina cambiata»: non verificato. Oggi il catalogo `knowledge/sources.yaml` non ha fonti url, quindi non ci sono dati di produzione toccati.
- Suite e2e del kernel non eseguita: `gas.py` non è toccato.

**Memoria**: riga #1061 e una lezione committate da sole con `scripts/commit_memoria_revisore.sh` (937d9c20). Il diff staged è intatto, stesso sha256 fdb117ab, e non è stato committato. Sonde e mutanti stanno in `/tmp/claude-0/s/503663808920/scratchpad/scripts1061/sonda.py` e `/tmp/claude-0/s/503663808920/scratchpad/scripts1061/mutanti.py`. Il diff salvato è in `/tmp/claude-0/s/503663808920/scratchpad/staged1061.diff`.

## §5 DELTA TEST DEL MOTORE

- `gas.py` non toccato.
- `tests/test_unit_ingest_fonti.py`: 42 → 51 passed; con `tests/test_unit_handoff_check.py` 95 passed (rilanciati anche dal revisore #1061).
- Nessun FAIL.

## §6 STATO CI

Run del branch `claude/conoscenza-web-rifinita` alla scrittura (`gh api …/actions/runs?branch=claude/conoscenza-web-rifinita`):

```
50411466941 verifica-bot 6fadaecd completed skipped
50411462107 CI 6fadaecd in_progress null
```

Mappatura commit→run:
- 6fadaecd (head del push): run CI 50411462107, in corso alla scrittura dell'handoff; verifica-bot 50411466941 skipped (etichetta `verifica` non ancora messa).
- 937d9c20, ce2e079e: nessuna run su questo SHA (pushati insieme all'head; il loro albero è compreso in quello di 6fadaecd).
- Commit di fine-task (questo handoff): run non ancora disponibile alla scrittura dell'handoff.

## §7 RISERVE APERTE

- R-1061-1 BASSA: il test del pavimento non uccide i mutanti «un terzo» e «2/5»; il «+1» dell'a capo senza test.
- R-1061-2 BASSA: la neutralizzazione si appoggia a `_pulisci` del lettore per i caratteri di controllo (con un lettore iniettato «\x01[FONTE:» resterebbe); da dichiarare o allineare.
- R-1061-3 e R-1060-4 COSMETICHE: commento «(71) = 309», docstring del test del pavimento, «senza due punti» tra le forme non coperte, righe oltre 100 caratteri, riga vuota in fondo al test.
- `chunk_text` sfora il tetto di 2 caratteri (già su HEAD; fetta a parte).
- Dalla #524: R-1055-1 (parole dell'etichetta nell'indice di ricerca: intestazione in `gas.py` dopo la #518/#519), R-1055-4 (avviso con la versione nuova già attiva).

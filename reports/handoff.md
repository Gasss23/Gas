# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-22. Latenza della voce, fetta 2: suono locale «ho sentito» nell'ascolto del Mac (sotto-chat di M1, ramo `claude/voce-sentito`).

---

## §0 DECISIONI UMANE RICHIESTE

1. Nessuna decisione nuova. Il merge segue CLAUDE.md §10.
2. Dopo il merge (lo esegue M1 sul Mac):
   - `git pull` in `~/Gas`;
   - riavvio dell'ascolto;
   - prova a voce. Se il Pop dà fastidio: `GAS_ASCOLTO_SENTITO=0`, oppure un altro suono.

---

## §1 SCOPE & ESITO FETTE

- **Fetta 2 (fatta)**: suono «ho sentito» prima dell'invio al server. Parte appena la richiesta è chiusa, cioè dopo `GAS_ASCOLTO_SILENZIO` (0,8 s di default), più l'avvio di afplay, da misurare sul Mac. In tutto circa 0,8–1 s dalla fine della frase. Correzione della V-1 MEDIA della verifica esterna: prima qui c'era scritto «circa 0 s». La fetta 1 (processo `claude -p` pronto) è la PR #545.

---

## §2 GIT DIFF --STAT (sessione)

`git diff --stat e57012d..HEAD`; per `reports/handoff.md` i conteggi sono «n/d», perché il file cambia nel commit che lo contiene.

```
 .claude/agents/memoria_revisore.md |   5 ++
 clients/voice/ascolto.py           |  75 ++++++++++++++++++++++++-
 reports/bacheca.md                 |   1 +
 reports/diff_sessione.md           |  24 +++-----
 reports/handoff.md                 | n/d
 reports/stato_progetto.md          |   2 +
 reports/ultimo_report.md           |  77 +++++--------------------
 tests/test_unit_voce_ascolto.py    | 112 +++++++++++++++++++++++++++++++++++++
```

---

## §3 GIT LOG --ONELINE (sessione)

`git log --oneline e57012d..HEAD`, più il commit che contiene questo handoff.

```
(questo commit) revert(voce): riga della guida rimandata (neutral del bot su scripts/)
2fffe5a8 fix(voce): correzioni della verifica esterna su #546 (latenza dichiarata, 1/on, test di main, guida)
2adc0dae docs(report): §3 dell'handoff rigenerato (V-1 bot #546)
3b005881 docs(report): handoff della #546 con le correzioni del bot e la review #1078-L
8cf0499a docs(voce): GAS_ASCOLTO_SENTITO nell'elenco delle variabili; #546 nello stato (V-2, V-3 bot #546)
51e1543d docs(report): handoff della fetta 2 latenza voce
07eb924d docs(report): latenza voce fetta 2, handoff, stato, bacheca e memoria del revisore
fb620a9c feat(voce): suono locale «ho sentito» a fine richiesta (latenza voce, fetta 2)
```

---

## §4 VERDETTO DEL REVISORE (per commit motore)

Review #1074-L (primo giro):

## VERDETTO: APPROVATO CON RISERVE

Review #1074-L. Ramo claude/voce-sentito su e57012d. Diff staged: 2 file, +146/−2, sha256 e6a968e4.

**Elementi del diff esaminati**
- `clients/voice/ascolto.py:795` — in `turno()` chiama `self.sentito()` dopo `t0` e prima di `invia`/`invia_seguito`, dentro un try/except che scrive solo il tipo dell'eccezione. Rischio: il suono che finisce nella richiesta, oppure un crash se manca afplay. Esito: **ok**. I blocchi della richiesta sono già registrati quando il suono parte, quindi non lo contengono. Un FileNotFoundError di Popen viene preso qui e la richiesta parte comunque (§9). Il test `test_sentito_rotto_non_ferma_la_richiesta` lo conferma.
- `clients/voice/ascolto.py:1434` — `suono_sentito`: accetta un nome solo se rispetta `[A-Za-z0-9_-]{1,40}` e lo cerca in `/System/Library/Sounds`, oppure un percorso assoluto che esiste (`isfile`). Rischio: path traversal o iniezione di opzioni in afplay. Esito: **ok**. `../Pop` e `Pop.aiff/../x` vengono rifiutati (i test lo coprono). I comandi passano come lista, senza shell. Il percorso finale comincia sempre con `/`, quindi non può essere letto come opzione. Il valore lo decide solo l'operatore, nell'ambiente.
- `clients/voice/ascolto.py:1454` — `suona_senza_aspettare`: Popen non bloccante più un thread daemon che fa `wait(3 s)` e poi `kill` + `wait`. Rischio: processi afplay che restano accesi. Esito: **riserva** (R-1074L-3). Durante il funzionamento non resta nessun processo: il test con un afplay finto da 30 s verifica che il thread lo ferma.
- `clients/voice/ascolto.py:1971` — in `main` il suono è acceso da ambiente; nel costruttore di `Ascolto` il default è la lambda spenta (`clients/voice/ascolto.py:465`). Esito: **ok**. I test esistenti non cambiano comportamento.
- `clients/voice/ascolto.py:838` (contesto, non toccato) — dopo l'invio riuscito c'è solo `_azzera()`, senza `_svuota()`. Esito: **riserva** (R-1074L-1).
- `tests/test_unit_voce_ascolto.py:4438` — controlla l'ordine «sentito, invio» su un primo turno e su un turno di seguito. Esito: **ok**. Ho provato due mutanti, «senza chiamata» e «suono dopo l'invio»: il test li ferma entrambi.

**Coerenza con la fetta 42**: «Sì, signore?» o il bip suonano dopo la parola di attivazione, il Pop dopo la fine della richiesta. Momenti diversi e suoni diversi da Tink (bip ok) e Basso (bip errore). Nessuna sovrapposizione: dopo un'interruzione il flusso resta bip, registrazione, poi turno con Pop. È in linea con l'obiettivo di latenza di M1 e non tocca guardrail, cap o `_get_window` (il diff è solo nel client del Mac).

**Riserve (tutte BASSE)**
- **R-1074L-1** (problema che c'era già): dopo l'invio i blocchi bufferizzati durante l'attesa vanno al rilevatore in `_ascolta_mentre_suona`, con la soglia dell'interruzione, e ora tra quei blocchi c'è anche il Pop. Il rischio pratico è nullo: il Pop dura circa 0,2 s, servono 3 blocchi di fila e il buffer di PortAudio probabilmente va in overflow durante l'invio. Un `_svuota()` subito prima di `clients/voice/ascolto.py:838` chiuderebbe il punto.
- **R-1074L-2**: il Pop suona anche sui turni di seguito che il server poi scarta («fine», cioè parlato della stanza) e sulle richieste scartate perché la trascrizione è vuota. L'operatore sente il cenno e poi nessuna risposta. Accettabile, ma da sapere quando si prova sul Mac.
- **R-1074L-3**: se `GAS_ASCOLTO_SENTITO` punta a un file lungo e il processo esce (SIGTERM), il thread daemon muore e afplay resta acceso fino alla fine del file. Inoltre un percorso che non esiste spegne il suono e nel log compare solo «suono «ho sentito» spento», senza il motivo.

**Test**: gli 11 test nuovi passano. In questo ambiente il file intero dà 407 passati e 22 falliti. I 22 rossi sono `test_installa_legge_il_env_come_gas[*]`, `test_dotenv_usa_il_caricatore_di_gas` e `test_registra_salva_i_file_nelle_cartelle_giuste`, tutti per `ModuleNotFoundError: openai` (importano gas.py) e non toccano il diff. Il «429 passed» dell'agente non l'ho riprodotto qui.

**Cosa non ho verificato**: il comportamento vero sul Mac (afplay reale, Pop a metà volume udibile, se il microfono raccoglie il Pop durante l'invio, overflow del buffer di PortAudio). Qui non si può riprodurre: Linux, senza afplay né sounddevice. Non ho misurato nemmeno il guadagno sul bersaglio «primo suono entro 1 s».

Memoria aggiornata, non committata: /tmp/claude-0/s/587668410355/scratchpad/wt/.claude/agents/memoria_revisore.md (riga #1074-L e una lezione).

Review #1075-L (secondo giro):

## VERDETTO: APPROVATO CON RISERVE

Review #1075-L, secondo giro. Diff staged su e57012d: 3 file, +158/−2, contando anche la memoria #1074-L. Sha256 del diff staged: f3d4e64f. La worktree coincide con l'indice.

**Elementi del diff esaminati**
- `clients/voice/ascolto.py:1450` — se il file del suono non esiste, ora il log dice il percorso e «non trovato», poi la funzione restituisce None. Rischio esaminato: un segreto che finisce nel log. Esito: **ok**. Il valore lo sceglie l'operatore ed è un percorso di file, non una credenziale. La prima riga del log arriva solo dopo i controlli già approvati (il nome semplice o il percorso assoluto), quindi il filtro anti-traversal resta com'era. Questo chiude la seconda parte di R-1074L-3.
- `tests/test_unit_voce_ascolto.py:4484` — `test_suono_sentito_file_mancante_dice_perche` verifica che con `/non/esiste.aiff` la funzione dia None e che il log contenga sia il percorso sia «non trovato». Esito: **ok**. Se si toglie la riga di log, il test diventa rosso.
- `clients/voice/ascolto.py:795` — la chiamata a `sentito()` prima dell'invio non è cambiata dal primo giro. Esito: **ok**, vale quanto detto in #1074-L.

**Test**: i 12 test del suono passano (`-k "sentito or suona_senza"`). Il dato di 429 passati nel venv con openai installato viene dall'agente: qui non l'ho riprodotto, perché in questo ambiente openai manca e i 22 test che importano gas.py restano rossi.

**Riserve ancora aperte (BASSE, da tracciare in stato_progetto.md)**
- **R-1074L-1**: dopo l'invio non c'è `_svuota()`, quindi quello che il microfono ha raccolto durante l'attesa (Pop compreso) arriva al rilevatore dell'interruzione. Il coordinatore lo lascia fuori scopo: aggiungerlo cambierebbe cosa sente l'interruzione e i conteggi dei test esistenti. Motivazione accettata.
- **R-1074L-2**: il Pop suona anche sui turni che il server poi scarta, cioè un cenno senza risposta.
- **R-1074L-3, prima parte**: se `GAS_ASCOLTO_SENTITO` punta a un file lungo e il processo esce (SIGTERM), afplay resta acceso fino alla fine del file.

**Cosa non ho verificato**: il comportamento vero sul Mac (afplay reale, volume, se il microfono sente il Pop) e la latenza misurata. Non si può riprodurre su Linux senza afplay e sounddevice.

Riga #1075-L aggiunta, non committata, in /tmp/claude-0/s/587668410355/scratchpad/wt/.claude/agents/memoria_revisore.md.

Review #1078-L (terzo giro, solo docstring e stato):

## VERDETTO: APPROVATO

Review #1078-L, terzo giro sulla PR #546. Diff staged su 51e1543: 2 file, +7/−2, sha256 6ef2ccc7. Nessun codice eseguibile.

**Elementi esaminati**
- `clients/voice/ascolto.py:64` — aggiunge `GAS_ASCOLTO_SENTITO` all'elenco delle variabili d'ambiente nella docstring (V-2 del bot su 51e1543d). Rischio esaminato: un testo che descrive un comportamento diverso da quello del codice. Esito: **ok**. Il testo corrisponde a `suono_sentito`, riga per riga:
  - vuoto = Pop;
  - 0, no, off, false e spento lo spengono;
  - un nome vale solo se rispetta `[A-Za-z0-9_-]`, altrimenti serve un percorso assoluto;
  - un valore non valido o un file mancante spengono il suono e scrivono una riga nel log (`clients/voice/ascolto.py:1448` e `clients/voice/ascolto.py:1452`).

  Il modulo si analizza senza errori (`ast.parse` ok).
- `reports/stato_progetto.md:120` e `reports/stato_progetto.md:155` — la voce «(nuova)» diventa **#546** in tutte e due le righe (V-3). Esito: **ok**. Le riserve R-1074L-1, R-1074L-2 e la prima parte di R-1074L-3 restano tracciate con lo stesso testo.

**Cosa non ho verificato**: che la PR #546 sia ancora aperta e che il suo head corrisponda, perché non ho controllato via API. Non ho rilanciato la suite: la docstring non cambia il comportamento.

Riga #1078-L aggiunta, non committata, in /tmp/claude-0/s/587668410355/scratchpad/wt/.claude/agents/memoria_revisore.md.

Review #1079-L (quarto giro, correzioni della verifica esterna):

## VERDETTO: APPROVATO CON RISERVE

Review #1079-L, quarto giro sulla PR #546. Diff staged su 2adc0da: 7 file, +40/−14, sha256 f3e8108c. Le correzioni rispondono ai cinque punti della verifica esterna (V-1…V-5): tutte presenti, una sola nota cosmetica.

**Elementi del diff esaminati**
- `clients/voice/ascolto.py:1449` — ora 1, on, si, sì, yes, true e acceso valgono il Pop (V-2). Rischio esaminato: un valore di accensione che finisca in mezzo ai nomi di suono o ai controlli sul percorso. Esito: **ok**. Il confronto avviene prima del ramo `isabs` e della regex, i valori di spegnimento sono controllati per primi e il filtro anti-traversal non cambia.
- `clients/voice/ascolto.py:274` — il commento non promette più «circa 0 s»: il suono parte dopo `GAS_ASCOLTO_SILENZIO`, 0,8 s di default (V-1, MEDIA). Esito: **ok**. Il testo corrisponde al flusso: `turno()` parte solo quando `registra` ha chiuso la richiesta. Anche `reports/ultimo_report.md`, l'handoff §1 e lo stato ora dicono «circa 0,8–1 s».
- `tests/test_unit_voce_ascolto.py:4535` — `test_main_passa_il_suono_sentito_ad_ascolto` (V-3) verifica, tramite `_main_finto`, che `main` passi davvero `sentito` ad `Ascolto`, sia acceso sia con `0`. Esito: **ok**. Senza `sentito=sentito` il test va in KeyError.
- `tests/test_unit_voce_ascolto.py:4528` — test parametrizzato sui 7 valori di accensione. Esito: **ok**. I 20 test del suono passano, e il conteggio «20 nuovi» dei report torna (12 di prima + 7 + 1).
- `scripts/voce/LEGGIMI.md:231` — nuova riga della tabella delle regolazioni (V-4). Esito: **ok**.

**Riserva**
- **R-1079L-1 (COSMETICA)**:
  - nella docstring (`clients/voice/ascolto.py:65`) l'a capo è spezzato: «spento; un nome» resta da solo su una riga;
  - l'elenco della docstring non riporta «sì» e «acceso», che il codice accetta;
  - la riga di LEGGIMI non dice che 1/on/… accendono il Pop.

  Le riserve BASSE R-1074L-1, R-1074L-2 e la prima parte di R-1074L-3 restano invariate.

**Cosa non ho verificato**:
- la latenza vera di 0,8–1 s sul Mac, perché qui non ci sono afplay né microfono;
- il dato CI scritto nell'handoff §6 (run 51058610198 e i 430 passed): non l'ho controllato via API;
- la suite completa da 438 test: in questo ambiente manca openai, quindi ho fatto girare solo i test del suono.

Riga #1079-L aggiunta, non committata, in /tmp/claude-0/s/587668410355/scratchpad/wt/.claude/agents/memoria_revisore.md.

---

## §5 DELTA TEST DEL MOTORE

- `tests/test_unit_voce_ascolto.py`: da 418 a 438 passed (20 nuovi), nel venv con i requirements installati.
- Motore (`gas.py`, `brains/`, `modules/`) non toccato.

---

## §6 STATO CI

Sull'head 2adc0dae: `unit-suite` success (430 passed nel passo «voce H24», run 51058610198), `handoff-check` success, `verifica-bot` success. Sul nuovo head l'esito si legge sulla PR.

---

## §7 RISERVE APERTE

- Verifica esterna su 2adc0dae (https://github.com/Gasss23/Gas/pull/546#issuecomment-7951576427, APPROVATO CON RISERVE): V-1 MEDIA (latenza «circa 0 s» sbagliata: in realtà dopo 0,8 s di silenzio), V-2 e V-3 BASSE e V-5 COSMETICA, corrette (review #1079-L). La V-4 BASSA (riga nella guida `scripts/voce/LEGGIMI.md`) era corretta in 2fffe5a, ma è tolta di nuovo: con un file di `scripts/` il bot dà `neutral` (macchina del bot). Resta aperta, nello stato. Resta R-1079L-1 COSMETICA (a capo e valori nella docstring e nella guida), in `reports/stato_progetto.md`.

- Bot su 3b005881 (verifica-bot success, APPROVATO CON RISERVE): V-1 BASSA (§3 citava uno SHA vecchio, ora rigenerato con `git log`), V-2 COSMETICA (descrizione della PR, aggiornata).

- Bot su 51e1543d (verifica-bot success, APPROVATO CON RISERVE): V-1 BASSA (§2 non reale, ora rigenerato con `git diff --stat`), V-2 BASSA (`GAS_ASCOLTO_SENTITO` mancava nell'elenco delle variabili, aggiunto in 8cf0499), V-3 COSMETICA (#546 nello stato, aggiunto in 8cf0499).

- R-1074L-1, R-1074L-2 e R-1074L-3 (prima parte), tutte BASSE: sono in `reports/stato_progetto.md`.

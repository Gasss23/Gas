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

- **Fetta 2 (fatta)**: suono «ho sentito» prima dell'invio al server, in circa 0 s dalla fine della frase. La fetta 1 (processo `claude -p` pronto) è la PR #545.

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |   2 +
 clients/voice/ascolto.py           |  67 ++++++++-
 reports/bacheca.md                 |   1 +
 reports/diff_sessione.md           |  ++--
 reports/handoff.md                 |  ++--
 reports/stato_progetto.md          |   2 +
 reports/ultimo_report.md           |  ++--
 tests/test_unit_voce_ascolto.py    |  91 ++++++++++++
```

---

## §3 GIT LOG --ONELINE (sessione)

```
(commit dell'handoff: questo)
07eb924 docs(report): latenza voce fetta 2, handoff, stato, bacheca e memoria del revisore
fb620a9 feat(voce): suono locale «ho sentito» a fine richiesta (latenza voce, fetta 2)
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

---

## §5 DELTA TEST DEL MOTORE

- `tests/test_unit_voce_ascolto.py`: da 418 a 430 passed (12 nuovi), nel venv con i requirements installati.
- Motore (`gas.py`, `brains/`, `modules/`) non toccato.

---

## §6 STATO CI

Da leggere sulla PR dopo il push.

---

## §7 RISERVE APERTE

- R-1074L-1, R-1074L-2 e R-1074L-3 (prima parte), tutte BASSE: sono in `reports/stato_progetto.md`.

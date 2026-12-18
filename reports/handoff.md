# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-18 — Trascrizione Groq con connessione tenuta aperta

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR del ramo `claude/voce-stt-keepalive` secondo CLAUDE.md §10.
2. Dopo il merge, sul Mac: `git pull` in `~/Gas` e riavvio del server voce e del bot Telegram.

---

## §1 SCOPE & ESITO FETTE

- **Connessione verso Groq tenuta aperta (R8 «risposta più rapida»)**: `FATTA`

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |   1 +
 modules/voice/stt.py               | 160 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++------------------
 reports/diff_sessione.md           |  18 ++++--------
 reports/handoff.md                 | n/d
 reports/stato_progetto.md          |   1 +
 reports/ultimo_report.md           |  39 ++++++--------------------
 tests/test_unit_voice_stt.py       | 215 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
```

NB: la riga di `reports/handoff.md` porta `n/d` (il suo conteggio non è misurabile mentre si scrive) e la riga di totale è tolta (regola «n/d», decisione dell'operatore del 2026-10-24).

## §3 GIT LOG --ONELINE (sessione)

```
fb86cac9 feat(voce): connessione a Groq tenuta aperta tra un turno e l'altro (R8 risposta più rapida)
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

Commit fb86cac9 (`modules/voice/stt.py`, `tests/test_unit_voice_stt.py`): review #1032-S, verdetto integrale:

## VERDETTO: APPROVATO CON RISERVE

Review #1032-S. Ho esaminato il diff staged del ramo claude/voce-stt-keepalive, che parte da 90523ad1: 3 file, +350/−26. Lo sha256 del diff è ec604c50 e il diff coincide byte per byte con dstt.diff (controllato con cmp). Prima ho letto, dal worktree, CLAUDE.md (sezioni 5, 8 e 9), le righe di reports/stato_progetto.md che riguardano R8 e il keep-alive, e la memoria del revisore. Nella memoria ci sono le lezioni #765-M2, #770-M2 e #771-M2 sul keep-alive del TTS, e le ho applicate qui.

**Elementi del diff esaminati**
1. `modules/voice/stt.py:163` — una richiesta si ripete solo se `conn.request` fallisce con un errore di `_CONN_CHIUSA`, solo su una connessione RIUSATA e solo al primo tentativo. Rischio: la richiesta ripetuta dopo che è già arrivata a Groq (doppio addebito, doppia trascrizione). Se l'invio fallisce a metà, a Groq manca una parte del corpo dichiarato da Content-Length, quindi non può aver trascritto niente. Al secondo giro la connessione è nuova (`riusata` False), quindi non c'è un terzo tentativo. Il mutante "si riprova anche su una connessione nuova" è preso da `tests/test_unit_voice_stt.py:1492`. — ok
2. `modules/voice/stt.py:171` — `getresponse()` e `read()` stanno fuori dal ciclo che ripete: qualunque errore dopo l'invio risale e non si ripete. Il test `tests/test_unit_voice_stt.py:1517` lo prova (RemoteDisconnected dopo l'invio: 2 richieste in tutto, una sola connessione, chiusa). — ok
3. `modules/voice/stt.py:174` — l'HTTPException in risposta o in lettura diventa `OSError("risposta rotta (...)")`, come in `modules/voice/stt.py:441` (strada senza riuso, identica a main). Gli errori dell'invio risalgono grezzi come in main, compreso CannotSendRequest, che non è un OSError. Gli OSError (timeout, rete) risalgono così come sono. Rischio: cambiare quello che vedono i chiamanti `modules/voice/server.py:1692` e `modules/telegram/bot.py:288`. Non lo cambia: tipi e messaggi sono identici. — ok
4. `modules/voice/stt.py:447` — `_esito_groq` è uguale riga per riga al ramo 200/non-200 di main: cambia solo `resp.status`, che diventa il parametro `status`. Allucinazione, risposta incerta, JSON rotto, risposta che non è un oggetto e `Groq {status}: {msg[:300]}` restano invariati. — ok
5. `modules/voice/stt.py:166` e la riga 175 dello stesso file — qualunque `BaseException` chiude la connessione del thread, sia nella fase di invio sia in quella di risposta. Ho tolto la chiusura nella fase di risposta (mutante) e un test l'ha preso. `tests/test_unit_voice_stt.py:1608` copre KeyboardInterrupt durante l'invio. — ok
6. `modules/voice/stt.py:429` — con `_conn_factory` o `GAS_STT_KEEPALIVE=0` si passa dalla vecchia strada, con la connessione chiusa sempre. — ok
7. Thread-safety (contesto): `modules/voice/server.py:2009` usa un HTTPServer a un solo thread, e il bot chiama la trascrizione dal ciclo principale (`modules/telegram/bot.py:1070`). `threading.local` funziona e non c'è niente di condiviso tra thread. — ok
8. Log: il diff non aggiunge nessun log. Il test con caplog conferma che nel log non finiscono né il testo trascritto né "Bearer". — ok
9. Coerenza col TTS: ricalca `modules/voice/tts.py:118`. Ci sono due differenze volute: gli errori dell'invio non vengono avvolti in OSError (così restano identici a main per la trascrizione) e manca il `settimeout` per ogni chiamata (il timeout della trascrizione è una costante). — ok

**Test che ho rilanciato:** test_unit_voice_stt.py e test_unit_voice_tts.py, 236 passed. Ho provato 5 mutanti e li prende tutti: BaseException in fase di risposta che non chiude, nuovo tentativo anche su connessione nuova, `_conn_caduta` sempre False, `will_close` ignorato, HTTPException non avvolto. Dopo le prove il working tree è stato ripristinato e lo sha del diff è rimasto ec604c50.

**Riserve**
- R-1032S-1 COSMETICA: il nome di `test_stt_keepalive_esiti_uguali_a_senza_riuso` promette un confronto con la strada `_conn_factory`, ma il test controlla solo i messaggi attesi. Il confronto vero l'ho fatto io leggendo il codice (punto 4).
- Nota dell'esecutore sul limite dei 20 s: è già scritta nella riga del ramo in stato_progetto.md e nel commento del codice, quindi non serve altro. Conviene ripeterla nell'handoff e nel report: il guadagno si vede solo nei turni a meno di 20 s l'uno dall'altro. Per il bot Telegram, dove i vocali arrivano di solito a minuti di distanza, il guadagno sarà quasi sempre zero.

**Rischi che NON ho verificato**
- Comportamento contro il vero api.groq.com: non l'ho riprodotto in questo ambiente. Non so se i ticket TLS rendono leggibile il socket a riposo (vorrebbe dire niente riuso, ma resta sicuro), quanto dura il timeout d'inattività di Groq, né cosa succede con un NAT che perde la connessione in silenzio entro 20 s: in quel caso si aspettano 30 s e il turno fallisce senza nuovo tentativo, lo stesso rischio residuo già accettato per il TTS.
- Non ho rilanciato le suite voice_server, contesto e telegram_voce: i 532 passed sono dichiarati dall'esecutore.

**Memoria:** riga `#1032-S` aggiunta in coda a /tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/wtstt/.claude/agents/memoria_revisore.md. Non l'ho messa in staging né committata, come chiesto. Nessuna lezione nuova.

## §5 DELTA TEST DEL MOTORE

- Nessuna modifica a `gas.py`; suite del kernel non rieseguita.
- `tests/test_unit_voice_stt.py` + `tests/test_unit_voice_tts.py`: 236 passed (esecutore e revisore #1032-S). voice_server + voice_contesto + telegram_voce: 532 passed (esecutore).

## §6 STATO CI

Nessuna run sul ramo alla scrittura dell'handoff (primo push con il commit di fine-task).

## §7 RISERVE APERTE

- R-1032S-1 COSMETICA: il nome di `test_stt_keepalive_esiti_uguali_a_senza_riuso` promette un confronto con la strada senza riuso, ma controlla solo i messaggi attesi.
- Limite dichiarato: guadagno solo nei turni a meno di 20 s l'uno dall'altro (sul bot Telegram quasi sempre zero).
- Non verificato: comportamento contro il vero api.groq.com (inattività reale, ticket TLS, connessione persa in silenzio entro 20 s → 30 s di timeout, come il TTS).

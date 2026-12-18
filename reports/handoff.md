# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-18 — Errori TLS ammessi al nuovo tentativo (V-1 bot #511)

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR del ramo `claude/voce-tls-riprova` secondo CLAUDE.md §10.
2. Dopo il merge, sul Mac: `git pull` in `~/Gas` e riavvio del server voce e del bot Telegram.

---

## §1 SCOPE & ESITO FETTE

- **Errori TLS della connessione riusata ammessi al nuovo tentativo (V-1 bot #511)**: `FATTA`

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |  1 +
 modules/voice/stt.py               |  6 +++++-
 modules/voice/tts.py               |  6 +++++-
 reports/diff_sessione.md           | 12 ++++++------
 reports/handoff.md                 | n/d
 reports/stato_progetto.md          |  2 +-
 reports/ultimo_report.md           | 17 ++++++++---------
 tests/test_unit_voice_stt.py       | 13 +++++++++++++
 tests/test_unit_voice_tts.py       | 12 ++++++++++++
```

NB: la riga di `reports/handoff.md` porta `n/d` (il suo conteggio non è misurabile mentre si scrive) e la riga di totale è tolta (regola «n/d», decisione dell'operatore del 2026-10-24).

## §3 GIT LOG --ONELINE (sessione)

```
0a061f75 fix(voce): errori TLS di una connessione riusata ammessi al nuovo tentativo (V-1 bot #511)
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

Commit 0a061f75 (`modules/voice/stt.py`, `modules/voice/tts.py`, test): review #1033-S, verdetto integrale:

## VERDETTO: APPROVATO CON RISERVE

Review #1033-S del diff staged nel ramo claude/voce-tls-riprova (5 file, +36/−3). Lo SHA-256 del diff staged è a5bc6d6f…, identico a quello della copia /tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/dtls.diff. Prima di giudicare ho letto CLAUDE.md, la riga del ramo in reports/stato_progetto.md e la memoria del revisore.

**Elementi esaminati**
- `modules/voice/stt.py:103` — aggiunge `ssl.SSLEOFError` e `ssl.SSLZeroReturnError` alla tupla `_CONN_CHIUSA`. Rischio: un nuovo tentativo dopo l'invio porterebbe a una doppia trascrizione e a un doppio conteggio. Esito: ok. La tupla compare solo in `modules/voice/stt.py:165`, cioè nell'except attorno a `conn.request`. `getresponse` e `read` (`modules/voice/stt.py:171`) stanno in un try a parte, senza nuovo tentativo.
- `modules/voice/tts.py:86` e `modules/voice/tts.py:152` — stessa aggiunta nel TTS, anche qui usata solo nella fase di invio. La lettura della risposta (`modules/voice/tts.py:165`) non riprova mai. Esito: ok.
- La richiesta può essere arrivata intera al server? Esito: ok. `conn.request` non legge niente, scrive soltanto con sendall. Se sendall solleva un errore, una parte dei byte non è stata accettata dal sistema operativo. Con HTTP/1.1 e un Content-Length dichiarato (`modules/voice/stt.py:430`), un corpo incompleto non può essere elaborato dal server. È lo stesso ragionamento che già vale per BrokenPipeError e ConnectionResetError, già presenti nella tupla. `SSLZeroReturnError` in scrittura arriva solo dopo che il server ha già chiuso la sessione TLS (close_notify), quindi in quel caso non parte nessun byte.
- Cambio del tipo di errore per i chiamanti del TTS. Esito: ok. Entrambe le classi sono sottoclassi di OSError (verificato con `__mro__`). Prima un SSLEOFError risaliva così com'era, ora diventa `OSError("risposta rotta (SSLEOFError)")`. `modules/voice/server.py:1940` cattura OSError e `modules/telegram/bot.py:1743` cattura Exception, quindi per loro non cambia niente. Nell'STT l'errore non ripetuto risale ancora grezzo come prima, e `modules/voice/server.py:1719` lo cattura come OSError. Nessun altro punto di modules/ o gas.py cattura SSLError in modo specifico.
- Test nuovi: `tests/test_unit_voice_stt.py:1641` e `tests/test_unit_voice_tts.py:695`, parametrizzati sui due errori. Controllano una sola richiesta sulla connessione nuova e la chiusura della vecchia. Esito: ok.

**Prove**
- tests/test_unit_voice_stt.py e tests/test_unit_voice_tts.py: 240 passed.
- Mutante (tolti gli errori ssl dalla tupla dell'STT): 2 test falliscono. Ho poi ripristinato il file: nessuna modifica non staged sul codice.

**Riserve**
- R-1033S-1 COSMETICA: nel TTS, un SSLEOFError durante l'apertura (handshake TLS) di una connessione nuova, quindi senza nuovo tentativo, ora si presenta come «risposta rotta». Il nome è impreciso, ma succede già oggi con ConnectionResetError. Nessun test copre questo caso.

**Rischio escluso**
- Non ho verificato quale errore TLS diano davvero Groq ed ElevenLabs, con l'OpenSSL del Mac, quando il server chiude una connessione riusata: non è riproducibile qui. Se dessero un `ssl.SSLError` generico (non EOF), quell'errore resterebbe senza nuovo tentativo.

**Wall of Shame**
- Il diff non tocca la cronologia né i tool: niente slicing della storia, niente simulazione di output.

**Memoria**
- Riga contatore #1033-S aggiunta in coda a /tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/wttls/.claude/agents/memoria_revisore.md. Non è in staging e non è committata, come richiesto. Nessuna lezione nuova.

## §5 DELTA TEST DEL MOTORE

- Nessuna modifica a `gas.py`; suite del kernel non rieseguita.
- `tests/test_unit_voice_stt.py` + `tests/test_unit_voice_tts.py`: 240 passed (questa sessione e revisore #1033-S), 4 test nuovi.

## §6 STATO CI

Nessuna run sul ramo alla scrittura dell'handoff (primo push con il commit di fine-task).

## §7 RISERVE APERTE

- R-1033S-1 COSMETICA: nel TTS un errore TLS all'apertura di una connessione nuova si presenta come «risposta rotta».
- Non verificato: quale errore TLS danno davvero Groq ed ElevenLabs col Mac (un `ssl.SSLError` generico resterebbe senza nuovo tentativo).
- Riserve della #511 (mergiata) riportate in `reports/stato_progetto.md`.

# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-20 — V1 fetta 1: dalla conversazione a voce al compito in coda

---

## §0 DECISIONI UMANE RICHIESTE

1. Un «sì» nel seguito (senza «Hey Jarvis») deve poter avviare il compito? Oggi no (nel seguito nessuno strumento, R-675-1-M2): cambio di sicurezza.
2. A voce anche i compiti a orario passano dal «Vado?»: va bene?
3. Merge della PR del ramo `claude/voce-v1-progetto` secondo CLAUDE.md §10.
4. Dopo il merge, sul Mac: `git pull` in `~/Gas`, riavvio del server voce e del bot Telegram.

---

## §1 SCOPE & ESITO FETTE

- **Conversazione guidata a voce e «Vado?»**: `FATTA`
- **Via solo da un sì vero dell'operatore, firme invariate**: `FATTA`
- **«A che punto sei?» e passi in /coda**: `FATTA`
- **Avviso a fine lavoro**: `C'ERA GIÀ`
- **Riga priorità V1-V5 nello stato (bot #540 V-2)**: `FATTA`

---

## §2 GIT DIFF --STAT (sessione)

BASE = a92a932a (main alla creazione del ramo).

```
 .claude/agents/memoria_revisore.md |   4 ++++
 gas.py                             |  58 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
 modules/sottofondo/__init__.py     |  91 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++--
 modules/voice/server.py            |  70 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++--
 reports/diff_sessione.md           |  16 +++++++++-------
 reports/handoff.md                 | n/d
 reports/roadmap.md                 |   2 +-
 reports/stato_progetto.md          |   2 ++
 reports/ultimo_report.md           |  31 +++++++++++++++++++------------
 tests/test_unit_kernel.py          | 136 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++-
 tests/test_unit_voice_server.py    | 111 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++--
```

NB: la riga di `reports/handoff.md` porta `n/d` (il suo conteggio non è misurabile mentre si scrive) e la riga di totale è tolta (regola «n/d», decisione dell'operatore del 2026-10-24).

## §3 GIT LOG --ONELINE (sessione)

```
ec45ac28 fix(voce): «Vado?» contato solo nella parte detta a voce (R-1047S-1)
423c7f55 feat(voce): V1 fetta 1, dalla conversazione a voce al compito in coda
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

Commit 423c7f55 (`gas.py`, `modules/voice/server.py`, `modules/sottofondo/__init__.py`, test): review #1047-S, verdetto integrale:

## VERDETTO: APPROVATO CON RISERVE

Review #1047-S. Diff staged di claude/voce-v1-progetto, partito da main a92a932a: 7 file, +454/−8. Lo sha256 del diff staged è b9521f6d, uguale prima e dopo la review e uguale alla copia in /tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/dv1.diff. Il worktree coincide con l'indice. Prima della review ho letto CLAUDE.md (§2, §5, §7, §8, §9), stato_progetto, roadmap §0 e la memoria del revisore.

**Test lanciati da me**
- tests/test_unit_kernel.py lanciato come script: 1450 PASS, 0 FAIL. Comprende T105V1a–e e il T105a adattato, con il round-trip §7 a più turni.
- tests/test_unit_voice_server.py: 368 passed (qui girano anche gli 11 test che all'esecutore risultavano saltati), compresi i 7 test V1.
- test_unit_sottofondo più test_unit_telegram_voce: 604 passed.

**Elementi del diff esaminati**
- `gas.py:1594` — `e_si_al_via` riconosce il sì con una lista bianca, sulla frase intera, al massimo 6 parole. Rischio: un «sì, ma…» o una negazione presi per un sì. Prove dirette: «va bene ma» → False, «certo che no» → False, «sì sì no» → False, «non vai» → False. «bene» da solo e «ok ok ok» → True, accettabile. Esito: ok.
- `gas.py:1607` — `chiede_il_via` scorre la storia con `reversed()`, senza slicing (§5 ok), salta i messaggi dei tool e vuole come ultimo messaggio una risposta di Gas col testo. Rischio: si fida di un «Vado?» che l'operatore non ha sentito. Esito: riserva R-1047S-1 (sotto).
- `gas.py:6781` — `_via_voce` è calcolato su `user_prompt` PRIMA che il messaggio entri nella storia (`gas.py:6855`), solo se il turno è a voce, non effimero e con `in_sottofondo` offerto. Rischi esclusi:
  - un sì scritto a testo: lì `_turno_voce` è falso e non c'è nessun cambio;
  - il turno effimero: `_turno_voce` è falso e lo strumento non è offerto;
  - i compiti in sottofondo: la richiesta è negata prima;
  - un testo iniettato nel piano: non può fabbricare il sì, che viene solo da `user_prompt`.

  Esito: ok.
- `gas.py:6326` — nel turno a voce senza firma, se manca il via torna `VIA_VOCE_MANCANTE`. Il via vale per un solo compito: viene consumato prima dei controlli su forte, tetto e notifiche, una scelta prudente. Il percorso a orario (`alle`) passa dallo stesso controllo. Con la finestra contaminata il cancello (`gas.py:7231`) parcheggia la chiamata per la firma prima di eseguirla; la firma poi esegue con `firmata=True`, che è più forte del sì. Cancello e firme non sono toccati. Esito: ok.
- `modules/voice/server.py:1299` — «a che punto sei?» ha una risposta fissa senza cervello, preceduta dai compiti finiti solo fuori dal seguito. `_finiti_jobs` si azzera a ogni richiesta (`modules/voice/server.py:1194`). I log non contengono testo dell'utente: solo `type(exc).__name__` o frasi fisse. Esito: ok. Riserva R-1047S-4 per il seguito.
- `modules/voice/server.py:1560` — `_via_nel_seguito`: nel seguito il «sì» dopo «Vado?» dà `RISPOSTA_VIA_SEGUITO` e non avvia niente. Fail-safe §9 rispettato (False sull'eccezione). Esito: ok.
- `modules/sottofondo/__init__.py:1854` — `avanzamento` dice il titolo del compito (80 caratteri), i minuti, i passi solo come numeri (il testo dei passi non c'è mai) e la percentuale. Il denominatore è sempre maggiore di zero perché `_leggi_piano` restituisce [] oppure da 1 a PIANO_PASSI_MAX passi validi. Tutto in try, con un warning senza testo. Esito: ok.
- `modules/voice/server.py:346` — `_PROGETTO_VOCE` è accodata sia a ISTRUZIONE_VOCE sia a ISTRUZIONE_VOCE_SCHERMO. Esito: riserva R-1047S-3.

**Riserve, tutte BASSE (da tracciare in stato_progetto.md)**
- R-1047S-1: `chiede_il_via` cerca «Vado?» in tutto il messaggio, anche nella parte dopo la riga vuota, che va a schermo e non viene detta. Prova: «Ti leggo i risultati?\n\nDettaglio… Vado?» → True. In questo caso l'operatore risponde «sì» a un'altra domanda e il via si apre. Correzione: cercare solo nella parte detta (prima di `_PARAGRAFO`) o nell'ultima frase.
- R-1047S-2: il «Vado?» non scade, e la storia resta su disco tra un riavvio e l'altro. Le risposte fisse che non entrano nella storia («a che punto sei?», via nel seguito, annullo) non lo chiudono. Quindi un «Hey Jarvis, ok» detto ore dopo, o subito dopo «a che punto sei?», vale come via.
- R-1047S-3: anche i vocali Telegram ricevono `_PROGETTO_VOCE`, tramite `istruzione_turno_voce(True)` in `modules/telegram/bot.py:1998`, ma il kernel lì non è a voce (manca `voce=True`). Il flusso «Vado?» quindi è chiesto solo dall'istruzione al modello, senza controllo del codice. Non è un indebolimento (prima non c'era nessun controllo), ma è un cambio di comportamento su Telegram non dichiarato e non provato. Va dichiarato, oppure applicato anche lì.
- R-1047S-4: nel seguito, «come va il lavoro …» detto dalla TV fa dire a voce il titolo del compito in corso. Il dato è dello stesso tipo che già escono da /coda e dalla frase dei compiti finiti.

**Cosa non ho verificato**
- Il comportamento reale sul Mac (microfono, trascrizione Groq, seguito con audio vero): non si riproduce in dev.
- I 7 mutanti dichiarati dall'esecutore non li ho rilanciati uno per uno. Ho controllato a lettura che T105V1a/b/d coprono la rimozione del controllo, del consumo del via e di `chiede_il_via`.
- La concorrenza tra una lettura di `kernel.history` dal thread HTTP e un turno in corso nello stesso server: dipende dal lock del server voce, che non ho analizzato. È comunque protetto dal try, con False in caso di errore.

**Memoria**
Ho aggiunto in coda a .claude/agents/memoria_revisore.md la riga contatore #1047-S e una lezione. Il file è nel worktree /tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/wtv1, NON in staging. Come chiesto non ho lanciato commit_memoria_revisore.sh: va committata dall'agente principale.

Commit ec45ac28 (`gas.py`, `tests/test_unit_kernel.py`): review #1048-S, verdetto integrale:

## VERDETTO: APPROVATO CON RISERVE

Review #1048-S. Diff staged di claude/voce-v1-progetto: 2 file, +9/−1; lo sha256 di ../dv1b.diff inizia con cd123f95.

Elementi esaminati:
- `gas.py:1620` — la parte detta ora si ricava con `re.split(r"\n[ \t]*\n", testo, maxsplit=1)[0]` e «Vado?» si cerca solo lì. Rischio esaminato: il separatore deve essere lo stesso del server. Esito: ok. È identico a `_PARAGRAFO` (`modules/voice/server.py:382`), usato da `parte_parlata` (`modules/voice/server.py:588`) e dall'anticipo della prima frase (`modules/voice/server.py:519`). Anche il caso `\r\n\r\n` è coerente: nessuno dei due lo divide (sonda fatta). R-1047S-1 è chiusa.
- `gas.py:1621` — i falsi negativi vanno nella direzione sicura: il sì viene negato con `VIA_VOCE_MANCANTE`, mai un via senza consenso. Due casi in cui la parte detta e quella controllata non coincidono:
  - **R-1048S-1 BASSA.** Il kernel non toglie le righe vuote iniziali, mentre `parte_parlata` e `frasi_voce` sì. La sonda `"\n\nPasso 1, passo 2. Vado?"` dà False, ma il server dice tutto il piano. Rimedio da una riga: `testo.strip()` prima dello split.
  - **R-1048S-2 BASSA (la domanda che mi hai fatto).** Senza schermo (formato `audio+pezzi`, `ISTRUZIONE_VOCE`, client H24 del Mac), `frasi_voce` (`modules/voice/server.py:428`) dice TUTTA la risposta, anche dopo la riga vuota. Sonda: `"Piano breve.\n\nPasso 1 e 2. Vado?"` viene detta per intero, compreso «Vado?», ma `chiede_il_via` dà False. Il sì viene negato e il modello rifà il piano: possibile giro a vuoto se ripete la stessa forma. Il caso è poco probabile, perché `ISTRUZIONE_VOCE` chiede 1-2 frasi senza formattazione. Un'eccezione nel kernel non conviene: il kernel non sa se c'è uno schermo, quindi bisognerebbe passargli quell'informazione. Rimedio economico: chiedere in `_PROGETTO_VOCE` e in `VIA_VOCE_MANCANTE` di mettere il piano e «Vado?» senza righe vuote prima.
- `tests/test_unit_kernel.py:13559` — caso «Vado?» solo nel dettaglio → False. Rischio: mutante «cerca in tutto il testo». Esito: ok, il caso lo prende (come dichiarato).
- `tests/test_unit_kernel.py:13561` — caso «Vado?» nella parte detta con dettaglio dopo → True. Rischio: una correzione troppo stretta che non trova più il «Vado?» legittimo. Esito: ok.

Cosa non ho verificato: non ho rilanciato la suite completa da 1450 PASS, né il mutante (mi fido del dato dichiarato). Ho fatto solo sonde dirette su `chiede_il_via`, `parte_parlata` e `frasi_voce`. Il comportamento reale del modello (se a voce mette davvero righe vuote) non si riproduce senza il cervello vivo.

Memoria: ho aggiunto la riga contatore #1048-S e una lezione in coda a `/tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/wtv1/.claude/agents/memoria_revisore.md`. Non l'ho messa in stage e non ho lanciato `scripts/commit_memoria_revisore.sh`, come mi hai chiesto: il commit della memoria resta a te. Il diff è in `/tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/dv1b.diff`.

## §5 DELTA TEST DEL MOTORE

- `tests/test_unit_kernel.py` (come script): 1450 PASS, 0 FAIL (esecutore, revisore #1047-S e questa sessione dopo ec45ac28), con il round-trip §7 a più turni T105V1a–e.
- `tests/test_unit_voice_server.py`: 357 passed, 11 skipped (esecutore); 368 passed (revisore #1047-S).
- `tests/test_unit_sottofondo.py` + `tests/test_unit_telegram_voce.py` + `tests/test_unit_voice_stt.py`: 803 passed (esecutore).
- Mutanti: 7 dell'esecutore presi; mutante di R-1047S-1 preso.

## §6 STATO CI

Nessuna run sul ramo alla scrittura dell'handoff (primo push con il commit di fine-task).

## §7 RISERVE APERTE

- R-1047S-2 BASSA: il «Vado?» non scade e resta su disco; le risposte fisse fuori dalla storia non lo chiudono.
- R-1047S-3 BASSA: i vocali Telegram ricevono l'istruzione del «Vado?» senza controllo del sì nel codice.
- R-1047S-4 BASSA: nel seguito «come va il lavoro» detto da altri fa dire il titolo del compito in corso.
- R-1048S-1 BASSA: righe vuote iniziali → «Vado?» detto ma non riconosciuto (sì negato).
- R-1048S-2 BASSA: senza schermo si dice tutto; un «Vado?» dopo la riga vuota non apre il via (direzione sicura).
- Non verificato: microfono e Groq veri sul Mac.

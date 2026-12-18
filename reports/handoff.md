# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-17 — Server voce: token di sessione a scadenza (R8 fetta 3, parte server)

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #496 (https://github.com/Gasss23/Gas/pull/496). Fetta di sicurezza: revisore APPROVATO CON RISERVE (§7), poi verifica esterna, bot e secondo passaggio di M1.
2. Secondo passaggio di M1 OK (17-12); M1 la mergia con la regola nuova (PR #492). Decisione presa da M1 su delega dell'operatore il 17-12: token di sessione B1, 12 ore. L'operatore può cambiarla.
3. Restano all'operatore: connessione cifrata (TLS o tunnel).

---

## §1 SCOPE & ESITO FETTE

- **Fetta 3 (B1) parte server — token di sessione a scadenza**: `FATTA`
- **Client che usano le sessioni (pagina, ascolto H24)**: `DEFERITA — clients/voice/ascolto.py e scripts/voce/ vietati a questa chat; fetta da assegnare`
- **Limite di richieste**: `SALTATA — già fatto nella fetta 1 (PR #358, 9-11)`

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |   4 ++++
 modules/voice/server.py            | 129 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++---
 reports/diff_sessione.md           |  25 +++++++++++++------------
 reports/handoff.md                 | n/d
 reports/proposta_voce_sicura.md    |   3 ++-
 reports/roadmap.md                 |   2 +-
 reports/stato_progetto.md          |   5 ++++-
 reports/ultimo_report.md           |  48 +++++++++++++++++++-----------------------------
 tests/test_unit_voice_server.py    | 137 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
```

NB: la riga di `reports/handoff.md` porta `n/d` (il suo conteggio non è misurabile mentre si scrive) e la riga di totale è tolta (regola «n/d», decisione dell'operatore del 2026-10-24). Base: merge-base con main dopo il merge di main nel ramo (83df60eb).

## §3 GIT LOG --ONELINE (sessione)

```
170b3f1d docs(stato): riga e riserve della #496 perse nel merge di main (bot #496 V-1 su 15f2759b)
15f2759b Merge remote-tracking branch 'origin/main' into tmp-496
05a03a25 docs(fine-task): report della fetta token di sessione del server voce, PR #496
2ee76791 feat(voce): token di sessione a scadenza nel server voce (R8 fetta 3, B1)
759d0834 chore(revisore): memoria review #999 — APPROVATO CON RISERVE
58d94c2a chore(revisore): memoria review #998 — APPROVATO CON RISERVE
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione. 15f2759b è il merge di main nel ramo (fatto da M1); 170b3f1d rimette in `reports/stato_progetto.md` la riga e le riserve della #496 perse in quel merge (bot #496 V-1 su 15f2759b, solo documenti, fuori dal perimetro di review).

## §4 VERDETTO DEL REVISORE (per commit motore)

Commit 2ee76791 (`modules/voice/server.py`, `tests/test_unit_voice_server.py`). Due verdetti integrali sullo stesso commit: #998 sul primo diff, #999-S dopo la correzione di R-998-1.

Review #998:

## VERDETTO: APPROVATO CON RISERVE

Review #998. Riguarda il diff staged di `claude/voce-token-sessione`, base 57bb9871: 5 file, +225/−6. Lo sha256 del diff staged è 719f7b23 e l'indice coincide con il working tree. Prima della review ho letto CLAUDE.md, lo stato del progetto (la riga del ramo) e la mia memoria.

**Elementi del diff esaminati**
- `modules/voice/server.py:944` — `_apri_sessione` risponde 403 se la richiesta non arriva col token lungo. Rischio esaminato (punto 1): un token di sessione rubato che si rinnova o diventa permanente. Esito **ok**: la scadenza viene fissata all'apertura e nessuna strada la allunga. Con un token di sessione `_chiudi_sessione` toglie solo la propria. Il mutante «`if False`» viene ucciso da `tests/test_unit_voice_server.py:2915`.
- `modules/voice/server.py:848` — confronto a tempo costante con TUTTE le sessioni, più `scade > adesso` (monotonic) a ogni richiesta. Esito **ok**: il mutante «scadenza ignorata» viene ucciso. `_token_ok` codifica in utf-8 prima di `compare_digest`, quindi un header non ASCII non fa sollevare un'eccezione.
- `modules/voice/server.py:905` — con `GAS_VOICE_SOLO_SESSIONE` acceso, il token lungo usato fuori dalle due rotte riceve 401 senza toccare `falliti`. Rischio esaminato (punto 2): il percorso del blocco degli IP. Esito **ok**: il controllo dell'IP bloccato (429) resta prima dell'autenticazione. Un token di sessione sbagliato conta come tentativo (`tests/test_unit_voice_server.py:2965`, `[401, 429]`). I mutanti «SOLO_SESSIONE spento» e «il 401 conta» vengono uccisi da `tests/test_unit_voice_server.py:2946`.
- `modules/voice/server.py:951` — memoria limitata (punto 6): al massimo 32 sessioni, le scadute vengono tolte all'apertura e, a lista piena, esce quella che scade per prima. Il tetto di 168 ore sta in `_sessione_secondi`. Esito **ok**: i mutanti «niente tetto», «max al posto di min» e «niente tetto alle ore» vengono uccisi.
- `modules/voice/server.py:840` — reset per richiesta di `_token_lungo`/`_sessione` (punto 3). Esito **riserva cosmetica**: il mutante che toglie il reset SOPRAVVIVE (56 passed). Oggi è equivalente: nel server non c'è `protocol_version`, quindi resta HTTP/1.0, una richiesta per connessione e per istanza. Se un giorno si passa al keep-alive HTTP/1.1, per esempio dietro il proxy della pagina che porta più client sulla stessa connessione da 127.0.0.1, senza il reset un token di sessione potrebbe aprire una sessione nuova. Manca un test che fissi il reset.
- Punto 4, dict di classe condiviso tra server. `_apri_sessione` e `_chiudi_sessione` costruiscono sempre una copia e la riassegnano su `cls`. L'ho provato: una sessione aperta sul server A dà 401 sul server B, e `VoiceHandler.sessioni` resta `{}`. Esito **ok**.
- Punto 5, log. Le righe «SESSIONE APERTA/CHIUSA», «AUTH TOKEN LUNGO FUORI SESSIONE» e «AUTH FAIL» riportano solo IP e numeri. `_send_json` non scrive il corpo nel log e il test della prima sessione controlla che nessuno dei due token compaia. Esito **ok**.
- Punto 7, coerenza. `reports/proposta_voce_sicura.md:45`, `reports/roadmap.md:252` e la riga in `reports/stato_progetto.md:72` dicono che la decisione è di M1 su delega, 12 ore, modificabile dall'operatore, coi client non toccati. Corrisponde al codice. Esito **ok**.

**Riserve**
- **R-998-1 BASSA**, da chiudere prima della fetta dei client. Un token di sessione SCADUTO, o perso con un riavvio, conta come tentativo sbagliato. L'ho provato con `GAS_VOICE_MAX_FALLITI=2`: tre richieste col token scaduto danno `[401, 429, 429]`. Sul Mac tutti i client arrivano da 127.0.0.1: un client che ritenta 10 volte col token scaduto blocca per 15 minuti anche la pagina e l'ascolto H24. Oggi non ha effetto perché nessun client usa le sessioni. I rimedi possibili: il client riapre la sessione al primo 401, oppure il server non conta i token che ha in memoria ma sono scaduti.
- **COSMETICA (test)**: il mutante del reset descritto sopra (`modules/voice/server.py:840`).
- **COSMETICA**: con il token lungo, «chiuse» conta anche le sessioni già scadute ma non ancora tolte.

**Prove fatte**
- Suite voice_server più telegram_voce sull'indice: 386 passed.
- Mutanti su una copia esportata dall'indice: 8 uccisi su 9, il nono è il mutante del reset descritto sopra.

**Rischio escluso**: non ho verificato il comportamento sul Mac (pagina, proxy, ascolto H24) né dietro un tunnel o TLS. I client non sono toccati da questa fetta e qui non si può riprodurre l'ambiente. Non ho fatto girare nemmeno la suite del kernel, perché il diff non tocca `gas.py`.

**Memoria**: ho aggiunto la riga `#998` e una lezione (cosa fa il tetto ai tentativi col token scaduto) in `/home/user/Gas/.claude/agents/memoria_revisore.md`. La riga è già committata da sola (58d94c2a) e l'indice del diff sotto review è rimasto intatto.

Review #999-S:

## VERDETTO: APPROVATO CON RISERVE

Review #999-S, il delta sulla #998. Diff staged di `claude/voce-token-sessione` sopra 57bb9871: 5 file, +267/−5, sha256 c2d3359a, indice uguale al working tree e sha uguale prima e dopo la review. La #998 di questo ramo è già nella memoria (commit 58d94c2a). Sul main aggiornato non c'è nessun #998 né #999, quindi il numero #999-S è libero.

**Elementi del diff esaminati**
- `modules/voice/server.py:857` — `_check_auth` riconosce un token che corrisponde a una sessione già scaduta (`scaduta = True`). Il confronto resta a tempo costante su tutte le sessioni. Rischio esaminato: che una sessione scaduta torni valida. Esito **ok**: «scaduta vale come valida» e «ritorna True» sono uccisi.
- `modules/voice/server.py:845` — azzera insieme `_token_lungo`, `_sessione` e `_scaduta`. Esito **ok**: la cosmetica della #998 è chiusa, perché il mutante «niente reset» ora viene ucciso da `tests/test_unit_voice_server.py:2943`. Lo è anche il mutante che toglie il solo reset di `_scaduta`.
- `modules/voice/server.py:925` — una sessione scaduta riceve 401 «Sessione scaduta» e il tentativo non conta. Il controllo dell'IP già bloccato (429) viene prima di questo punto. Rischio esaminato: che il ramo «non conta» diventi un modo per indovinare token senza essere bloccati. Esito **ok**: il ramo scatta solo se il token coincide con uno di 256 bit davvero emesso, quindi dice qualcosa solo a chi quel token lo aveva già. I mutanti «ramo spento» e «scaduta mai riconosciuta» sono uccisi da `tests/test_unit_voice_server.py:2929`.
- `modules/voice/server.py:967` — all'apertura di una sessione si tolgono solo le sessioni scadute da più di un giorno (`v + _SESSIONE_RICORDO_S > adesso`). Esito **riserva**, vedi R-999S-1. La memoria resta limitata dal tetto di 32: a tetto pieno escono per prime le scadute, perché hanno la scadenza più vicina.
- «chiuse» col token lungo ora conta solo le sessioni vive. Esito **ok**, ma senza test (mutante vivo).

**Riserve**
- **R-999S-1 BASSA (test)**: sopravvive il mutante `v > adesso` alla riga `modules/voice/server.py:967`, cioè la potatura senza il giorno di ricordo. Quel mutante riapre R-998-1 proprio nel caso reale: due client sullo stesso 127.0.0.1. L'ho provato con una sonda: l'ascolto H24 apre una sessione, la sessione scade, la pagina ne riapre una, H24 ritenta col token vecchio. Il codice risponde `[401, 401, 401]`, il mutante `[401, 429, 429]`. Il test della riga 2929 non riapre nessuna sessione, quindi non lo vede. Basta aggiungere al test una riapertura prima dei tentativi.
- **R-999S-2 BASSA (limite da scrivere nella proposta)**: tre casi dimenticano anche le sessioni scadute, e dopo i token vecchi tornano a contare per il blocco dell'IP:
  - «chiudi tutte» col token lungo;
  - il riavvio del server;
  - l'uscita dal tetto delle 32 sessioni.

  Il client deve quindi comunque riaprire la sessione al primo 401.
- **COSMETICHE**:
  - «attive %d» nel log di apertura conta anche le scadute ancora ricordate;
  - mancano i test su «chiuse solo vive» (mutante `len` vivo) e sul giorno di ricordo (mutante «ricordo infinito» vivo, innocuo grazie al tetto di 32).

**Prove fatte**
- Suite completa `tests/test_unit_voice_server.py` sull'indice esportato: 261 passed.
- Mutanti: 6 uccisi su 9. I 3 vivi sono quelli elencati sopra.

**Rischio escluso**: non ho rieseguito `test_unit_telegram_voce.py` sul delta, perché il delta tocca solo il server voce. Non ho verificato il comportamento sul Mac (proxy della pagina, ascolto H24): i client non sono toccati e qui non si può riprodurre l'ambiente.

**Memoria**: ho aggiunto la riga `#999-S` e una lezione in `/home/user/Gas/.claude/agents/memoria_revisore.md` («uno stato ricordato per non punire va provato col secondo client che nel frattempo fa la potatura»). Il commit è 759d0834, da solo, e l'indice sotto review è rimasto intatto. Una correzione: nella riga di memoria il punto «sessione scaduta riconosciuta» è citato come `modules/voice/server.py:855`; la riga esatta di `scaduta = True` è la 857.

## §5 DELTA TEST DEL MOTORE

- Nessuna modifica a `gas.py`; la suite del kernel non è stata rieseguita (il diff tocca solo il server voce).
- `tests/test_unit_voice_server.py`: 261 passed sul diff finale (rieseguita dal revisore #999-S), con 12 test nuovi della classe `TestR8TokenDiSessione`. Sul primo diff, `test_unit_voice_server.py` + `test_unit_telegram_voce.py`: 386 passed.
- Nessun FAIL.

## §6 STATO CI

Run sul branch al momento della scrittura (`gh api repos/Gasss23/Gas/actions/runs?branch=claude/voce-token-sessione`):

```
50189499245 verifica-bot 15f2759b completed success
50189495257 CI 15f2759b in_progress null
50180983906 verifica-bot 05a03a25 completed success
50180973342 verifica-bot 05a03a25 completed skipped
50180969088 CI 05a03a25 completed success
50180858179 verifica-bot 2ee76791 completed skipped
```

- 05a03a25 (fine-task precedente): CI e verifica-bot success (controllati via API il 17-12).
- 15f2759b (merge di main, M1): verifica-bot failure «NON approvata» per V-1 MEDIA (riga della #496 persa in stato_progetto), chiusa in 170b3f1d.
- 2ee76791, 58d94c2a, 759d0834: nessuna run propria (pushati insieme a una testa successiva).
- 170b3f1d e commit di fine-task: run non ancora disponibile alla scrittura dell'handoff.

## §7 RISERVE APERTE

- R-999S-1 BASSA: manca il test con un secondo client che riapre una sessione prima dei tentativi col token scaduto (mutante della potatura senza il giorno di ricordo vivo).
- R-999S-2 BASSA: riavvio, «chiudi tutte» e uscita dal tetto delle 32 dimenticano le sessioni scadute; i client devono riaprire la sessione al primo 401 (scritto nella proposta).
- COSMETICHE #999-S: «attive» nel log conta anche le scadute ricordate; mancano i test su «chiuse solo vive» e sul giorno di ricordo.

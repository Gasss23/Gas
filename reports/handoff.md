# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-18 — Voce: riserve basse di #498 e #499 sui token di sessione

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #501 (https://github.com/Gasss23/Gas/pull/501) secondo CLAUDE.md §10. Fetta di sicurezza (token): serve il secondo passaggio OK di M1.
2. Dopo il merge, sul Mac: `git pull` in `~/Gas`, poi riavvio di server voce, ascolto e pagina, in quest'ordine.

---

## §1 SCOPE & ESITO FETTE

- **Fetta 1 — Server: uscita dalla memoria piena (bot #498 V-1, R-1012S-1)**: `FATTA`
- **Fetta 2 — Server: test R-1007S-1 (bot #498 V-3)**: `FATTA`
- **Fetta 3 — R-999S-2 ridichiarata col terzo caso (bot #498 V-2)**: `FATTA`
- **Fetta 4 — Testo del 429 «sessioni_piene» (verifica esterna #498 V-3)**: `FATTA`
- **Fetta 5 — Client: «server vecchio» per 10 minuti, 401 al lungo che riapre (M1 su #499; R-1012S-2, R-1013S-3)**: `FATTA`
- **Fetta 6 — Client: Bearer vuoto per 60 s (bot #499 V-1)**: `FATTA`
- **Fetta 7 — Proxy: ripetizione fuori dal try (bot #499 V-2, R-1012S-3)**: `FATTA`
- **Fetta 8 — Chiusura della sessione all'uscita (bot #499 V-2 su 43bde592)**: `FATTA`
- **Fetta 9 — Limiti dichiarati (R-1010S-1, R-1011SM-1, R-1013S-1/2, sonda)**: `FATTA`
- **BASSE della #497 (bot.py)**: `DEFERITA — PR a parte, decisione di M1`
- **«chiudi» che segna anche le scadute, aperture «nel futuro» (M1 su #498)**: `SALTATA — trascurabili, restano dichiarate`

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |   6 ++++++
 clients/voice/ascolto.py           |  27 ++++++++++++++++++++-------
 clients/voice/browser_server.py    |  56 ++++++++++++++++++++++++++++++++++++++------------------
 clients/voice/sessione_voce.py     |  78 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++--------
 modules/voice/server.py            |  14 +++++++++++---
 reports/diff_sessione.md           |  19 +++++++++----------
 reports/handoff.md                 | n/d
 reports/proposta_voce_sicura.md    |   4 ++--
 reports/stato_progetto.md          |   1 +
 reports/ultimo_report.md           |  36 +++++++++++++++++++-----------------
 tests/test_unit_voice_server.py    | 238 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++-
```

NB: la riga di `reports/handoff.md` porta `n/d` (il suo conteggio non è misurabile mentre si scrive) e la riga di totale è tolta (regola «n/d», decisione dell'operatore del 2026-10-24).

## §3 GIT LOG --ONELINE (sessione)

```
055345e3 Merge remote-tracking branch 'origin/main' into claude/voce-sessione-basse2
0e35c1f8 fix(voce): riserve basse di #498 e #499 sui token di sessione
64b77374 chore(revisore): memoria review #1014 — APPROVATO CON RISERVE
93af1b5d chore(revisore): memoria review #1013 — APPROVATO CON RISERVE
711054c0 chore(revisore): memoria review #1012 — APPROVATO CON RISERVE
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione. 055345e3 è un merge di main senza differenze di contenuto (main aveva solo il commit di merge della #499, la cui testa 43bde592 è la base di questo ramo).

## §4 VERDETTO DEL REVISORE (per commit motore)

Commit 0e35c1f8 (`modules/voice/server.py`, `clients/voice/`, `tests/test_unit_voice_server.py`): review #1012-S sul primo diff, #1013-S sul delta che chiude R-1012S-1/2/3 e aggiunge la chiusura all'uscita, #1014-S sul delta che chiude R-1013S-3.

Review #1012-S:

## VERDETTO: APPROVATO CON RISERVE

Review #1012-S. Ramo `claude/voce-sessione-basse2` sopra 43bde592, diff staged di 7 file (+160/−35), sha256 del diff `cb99f903`. L'indice è rimasto com'era: il mutante che ho provato l'ho rimesso a posto e worktree e indice coincidono.

**Cosa ho guardato nel diff**
1. `modules/voice/server.py:1013` — a memoria piena ora esce chi ha il `_ricordo_fino` più basso. Rischio: che esca una sessione viva. Esito: **riserva** (R-1012S-1). Con l'orologio fermo o che va avanti va bene: una viva vale `v+86400`, che è più di `adesso+86400`, quindi più di ogni scaduta o chiusa. Con l'orologio spostato indietro invece la regola si rompe, e l'ho provato sul server vero con una sonda: tetto 3, durata 100 s, A aperta, B aperta e poi chiusa, orologio indietro di 1000 s, C aperta, D aperta → **esce C, che è ancora viva**. La causa: B è stata chiusa «nel futuro» e quindi si ricorda più a lungo di C. Con la chiave vecchia (minimo sul valore) usciva sempre la chiusa. Quindi il commento «con vive < _SESSIONI_MAX ce n'è sempre una» vale solo con l'orologio che non torna indietro. Correzione suggerita: chiave `lambda k: (sessioni[k] > adesso, _ricordo_fino(sessioni[k]))`. È BASSA: il client che perde la sessione riceve «scaduta» e la riapre.
2. `modules/voice/server.py:1005` — nuovo testo del 429 «sessioni_piene». Rischio: messaggio fuorviante. Esito: ok, e il test è aggiornato.
3. `clients/voice/sessione_voce.py:120` — 401 col token di sessione: la sessione si scarta e si ripete. Rischio: giro infinito. Esito: ok. `da_riprovare` si chiama solo con `tentativo == 0` (`clients/voice/ascolto.py:1220`) o con `_riprova=True` (`clients/voice/browser_server.py:243`), e `token()` non la chiama mai: il retry resta UNO.
4. `clients/voice/sessione_voce.py:123` — 401 al token lungo in modo «server vecchio»: si esce dal modo e si ripete. Rischio: raffiche che contano per il blocco dell'IP. Esito: **riserva** (R-1012S-2), provata con una simulazione. Il server vecchio risponde 404 su `/voce/sessione` PRIMA di controllare il token (lo dice il `do_POST` di #451). Quindi, con un server davvero vecchio e un token lungo sbagliato, ogni richiesta fa: lungo → 401 (conta) → `da_riprovare` azzera il modo vecchio → riapre → 404 → di nuovo lungo → 401 (conta). Risultato: 5 richieste = 10 tentativi che contano e 6 aperture. Con `GAS_VOICE_MAX_FALLITI=10` l'IP 127.0.0.1 (pagina compresa) si blocca dopo 5 richieste invece che dopo 10. Il numero resta limitato, non diventa una raffica, e il caso è un errore di configurazione (il blocco arriverebbe comunque). Correzione possibile: un flag del tipo «lungo appena rifiutato» che, se la riapertura dà ancora 404, fa restituire il Bearer vuoto (o non fa ripetere) per VECCHIO_S.
5. `clients/voice/sessione_voce.py:74` — il token lungo si usa solo se `adesso < _vecchio_fino`. Rischio: token lungo su richieste normali fuori dal modo vecchio. Esito: ok. Il lungo esce solo dal ramo del 404 o mentre il modo vecchio è attivo; dopo VECCHIO_S si riapre, e il 404 non conta per il blocco.
6. `clients/voice/sessione_voce.py:126` — Bearer vuoto dopo un'apertura fallita per la rete (codice 0). Rischio: dopo un 401 o un 429 dell'apertura si riaprirebbe a raffica. Esito: ok. `_ultimo_codice` si aggiorna insieme a `_riprova_da` solo nel ramo dei fallimenti; il `_riprova_da` vecchio che resta dopo un'apertura riuscita non conta, perché in quel caso `token()` non dà mai "". Il test `s2/s3` copre 401 e 429.
7. `clients/voice/browser_server.py:275` e `clients/voice/browser_server.py:361` — la ripetizione del proxy ora parte fuori dal try. Rischio: variabili non definite o una seconda risposta. Esito: ok nel codice, perché tutti gli except fanno `return` e `resp_*` sono definite nel ramo `else`. Però **riserva** (R-1012S-3): il mutante «ripetizione dentro il try» in `_inoltra_semplice` SOPRAVVIVE (29/29 test R8F4 verdi). Nessun test prova un errore (per esempio un BrokenPipe sulla pagina) durante la ripetizione. Quindi la tua frase «nessun mutante residuo» non regge per bot #499 V-2.
8. `clients/voice/ascolto.py:1187` — `_da_riprovare` ora passa da `SessioneVoce.da_riprovare`. Esito: ok.

**Prove**
- Test sulle sessioni in `tests/test_unit_voice_server.py`: 99 passati, 0 falliti.
- I tuoi 8 test nuovi: verdi in 2 giri su 2, nessuna instabilità vista.
- Sonda R-1012S-1 (pytest sul server vero): FALLISCE come previsto, cioè il difetto è confermato.
- Simulazione R-1012S-2: 10 tentativi che contano in 5 richieste.
- Nel diff non ci sono IP diversi da 127.0.0.1.

**Cosa non ho verificato**: la suite voce completa (la stai girando tu) e il comportamento sul Mac (macOS, orologio dopo lo stop, proxy della pagina col browser vero): non si può riprodurre qui. Non ho rifatto i tuoi 8 mutanti sul client, tranne quello di V-2 descritto sopra.

**Riserve da tracciare in `reports/stato_progetto.md`** (tutte BASSE):
- R-1012S-1: una sessione viva può uscire dalla memoria piena se l'orologio torna indietro.
- R-1012S-2: con server vecchio e token lungo sbagliato ogni richiesta fa 2 tentativi che contano invece di 1.
- R-1012S-3: il mutante V-2 del proxy è vivo; serve un test con un errore durante la ripetizione.

**Memoria**: riga #1012-S e 2 lezioni aggiunte in `/home/user/Gas/.claude/agents/memoria_revisore.md`, committate da sole (711054c0) con `scripts/commit_memoria_revisore.sh`. Il resto dell'indice non è stato toccato.

**File**
- Sonda: `/tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/test_sonda_1012.py`
- Copia di sicurezza usata per il mutante: `/tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/bs.bak`

Review #1013-S (delta):

## VERDETTO: APPROVATO CON RISERVE

Review #1013-S. È il controllo delle sole modifiche nuove (delta) rispetto alla #1012-S, sul diff staged di claude/voce-sessione-basse2 sopra 43bde592: 7 file, +358/−40, sha256 del diff 42669be3… Ho letto prima, come da obbligo, CLAUDE.md (sezioni 5, 8, 9), la riga 81 di reports/stato_progetto.md e la mia memoria.

Le tre riserve della #1012-S sono chiuse, con un test ciascuna e con mutanti miei uccisi. Il bot #499 V-2 è coperto. Restano tre riserve BASSE: la terza l'ho provata con una sonda, le prime due vengono dalla lettura del codice. Nessuna è bloccante.

Elementi del diff esaminati:
- `modules/voice/server.py:1014` — chiave di uscita `(sessioni[k] > adesso, _ricordo_fino(...))`. Rischio: una sessione viva fatta uscire con l'orologio spostato all'indietro. Una viva ha il valore maggiore di adesso, quindi True, e finisce in fondo. Chiuse (valore negativo) e scadute danno False e escono per prime. Il test r1012s1 riproduce la mia sonda. **ok**
- `clients/voice/sessione_voce.py:131` — guardia `not self._lungo_rifiutato` in `da_riprovare`. Rischio: un buco nel caso server aggiornato + `GAS_VOICE_SOLO_SESSIONE=1`. Il giro è: 401 al lungo, poi flag acceso, poi riapertura con 200 e flag riarmato a `clients/voice/sessione_voce.py:97`. Non c'è buco. Se la riapertura dà 401 (lungo sbagliato) si va al Bearer vuoto con attesa di 60 s. Le ripetizioni sono sempre al massimo UNA (`_riprova=False`). Il lungo esce solo dal modo «server vecchio». Mutanti: guardia tolta → ucciso; riarmo tolto → ucciso. **ok**
- `clients/voice/sessione_voce.py:110` — dopo il 404 con il flag acceso torna `""`. Mutante «torna sempre il lungo» → ucciso. **Riserva R-1013S-3**: il flag si riarma solo quando una sessione si apre. Sonda: server vecchio, un solo 401 al lungo, poi il lungo torna buono (t=100 dà 'lungo'). A t=700, cioè dopo i 10 minuti di attesa del modo «server vecchio» (`VECCHIO_S`), `token()` torna `''` e `da_riprovare("")` dà False. Effetto: per sempre, ogni 10 minuti una richiesta fallisce con 401 senza ripetizione. Quel 401 non conta per il blocco dell'IP. Il caso riguarda solo server vecchi, cioè la transizione.
- `clients/voice/sessione_voce.py:144` e `clients/voice/sessione_voce.py:148` — `chiudi`: toglie il token sotto lock e chiama fuori dal lock. Rischio: che mandi il token lungo. Viene mandato solo `_tok`, che è sempre un token di sessione (controllo `_TOKEN_RE`). Col server vecchio `_tok` è None, quindi non parte niente. Mutante `chiudi_fn(self._lungo)` → ucciso. Le eccezioni vengono intercettate e loggate (regola §9). **ok**, ma con la **Riserva R-1013S-1**: `chiudi` prende `self._lock`. Se un altro filo sta aprendo una sessione, il lock resta preso fino al timeout dell'apertura (10 s per l'ascolto). In più i 3 s di `clients/voice/ascolto.py:1186` e `clients/voice/browser_server.py:408` valgono per ogni singola operazione del socket, non in totale. Quindi l'uscita può aspettare più di 3 s. Su loopback resta limitata.
- `clients/voice/ascolto.py:1888` e `clients/voice/browser_server.py:476` — registrazione con atexit. **Riserva R-1013S-2**: dopo `chiudi` può restare vivo un filo (il download della conferma nell'ascolto, i gestori delle richieste nella pagina). Se chiama `token()`, riapre una sessione che poi non viene mai chiusa e consuma una delle 20 aperture all'ora. Il limite SIGTERM/kill è dichiarato nel docstring.
- `clients/voice/browser_server.py:278` e `clients/voice/browser_server.py:364` — le ripetizioni sono ora fuori dal try. Rischio: un doppio errore verso il client. Il test r1012s3 uccide il mutante «ripetizione dentro il try». **ok**

Mutanti miei: 4, tutti uccisi, nessuno residuo. Test mirati (sessioni, chiudi, lungo, riprova): 46 passati, 0 falliti. Ho usato solo 127.0.0.1. Nessuno slicing della history, nessuna simulazione di tool: il motore LLM non è toccato.

Cosa non ho verificato:
- La suite voce completa: la stai facendo girare tu.
- Il comportamento reale di atexit con launchd sul Mac: non si riproduce qui.
- La revoca dal server col token lungo («chiudi tutte»): fuori dal delta.

Memoria aggiornata (riga #1013-S più una lezione sul riarmo dei flag «già provato una volta») e committata: 93af1b5d. Il file è /home/user/Gas/.claude/agents/memoria_revisore.md.

Review #1014-S (delta):

## VERDETTO: APPROVATO CON RISERVE

Review #1014-S. È il delta rispetto a #1013-S. Ho esaminato il diff staged di claude/voce-sessione-basse2 sopra 43bde592 (sha256 del diff 52b28063). Prima della review ho letto CLAUDE.md, lo stato del progetto e la mia memoria.

**Elementi del diff esaminati**
- `clients/voice/sessione_voce.py:114` — nel ramo 404 di token(), se il segno `_lungo_rifiutato` è acceso lo spegne e restituisce "". Rischio esaminato: segno che resta acceso (R-1013S-3) oppure un secondo tentativo che conta per il blocco. Esito: ok. Ho provato il mutante «togli il reset» (cancellata la riga 115): r1013s3 e r1012s2 falliscono (2 failed), quindi il mutante muore. Ho ripristinato il file e la versione di lavoro è identica a quella staged.
- `clients/voice/sessione_voce.py:138` — da_riprovare col lungo accende il segno solo se c'è il modo «server vecchio» e il segno è spento. Rischio esaminato: un giro infinito. Esito: ok. Ho seguito il caso server vecchio + lungo sbagliato: lungo → 401 (conta) → riapri → 404 → "" → 401 (non conta). A quel punto da_riprovare("") dà False, perché il ramo 404 esce prima di impostare `_riprova_da`. La richiesta dopo ripete lo stesso giro, quindi c'è sempre UN solo 401 che conta per richiesta (R-1012S-2 resta chiusa).
- Contesto, file del diff: `clients/voice/ascolto.py:1235` (ripetizione solo con `tentativo == 0`) e `clients/voice/browser_server.py:358` (`_riprova`). In entrambi i chiamanti la ripetizione è al massimo una. Esito: ok.
- `tests/test_unit_voice_server.py:3641` e `tests/test_unit_voice_server.py:3654` — r1012s2 aggiornato (secondo giro uguale al primo, 3 aperture) e il nuovo r1013s3 (t=100 e t=VECCHIO_S+100 danno «lungo»). Esito: ok, corrispondono alla mia sonda di #1013-S.
- Caso server aggiornato + GAS_VOICE_SOLO_SESSIONE=1, provato con una sonda e un token esadecimale valido: 404 → lungo → 401 → da_riprovare True → apertura 200 → arriva il token di sessione, il segno si spegne e il modo «server vecchio» è spento. Comportamento invariato rispetto a prima. Esito: ok.

**Suite voce completa:** tests/test_unit_voice_server.py, 309 passati e 0 falliti (307 s). Test mirati 30/30.

**Riserva BASSA, R-1014S-1**
- Problema: se l'apertura che segue da_riprovare(lungo) non dà né 200 valido né 404 (rete giù, 401, 429, 200 non valido), il segno resta acceso.
- Effetto: al primo 404 successivo (server tornato vecchio) una sola richiesta parte con il Bearer vuoto anche se il lungo è buono.
- Peso: caso rarissimo, costa una richiesta e non conta per il blocco. Va tracciata nello stato; non blocca.

**Mutanti:** nessuno residuo. Il mio («togli il reset») è stato ucciso e il file è stato ripristinato.

**Rischio escluso:** non ho verificato il client vero contro un server vecchio reale in rete né sul Mac. Le prove sono sonde in-process su SessioneVoce con un apri finto e un orologio iniettato. Ho usato solo 127.0.0.1, nessun altro IP.

**Memoria:** riga #1014-S aggiunta a /home/user/Gas/.claude/agents/memoria_revisore.md e committata con scripts/commit_memoria_revisore.sh (commit 64b77374).

## §5 DELTA TEST DEL MOTORE

- Nessuna modifica a `gas.py` né ai test del kernel; suite del kernel non rieseguita (il diff tocca server voce e client voce).
- `tests/test_unit_voice_server.py` + `tests/test_unit_voce_ascolto.py`: 727 passed sul codice finale, 0 FAIL (prima della fetta: 704 + i 2 test del server portati dalla #498).

## §6 STATO CI

Run sul branch al momento della scrittura (`gh api repos/Gasss23/Gas/actions/runs?branch=claude/voce-sessione-basse2`):

```
50211227792 verifica-bot 055345e3 completed skipped
50211222688 CI 055345e3 in_progress null
```

- 711054c0, 93af1b5d, 64b77374, 0e35c1f8, 055345e3: pushati insieme; run (se presente sopra) sulla testa 055345e3, nessuna run propria sui commit intermedi.
- Commit di fine-task: run non ancora disponibile alla scrittura dell'handoff.

## §7 RISERVE APERTE

- R-1014S-1 BASSA: se l'apertura dopo un 401 al lungo non dà né 200 né 404, il segno resta acceso; al primo 404 successivo una sola richiesta parte col Bearer vuoto (non conta per il blocco).
- R-1013S-1 BASSA (dichiarata): `chiudi` all'uscita aspetta il lock di un'apertura in corso; i 3 s valgono per singola operazione del socket.
- R-1013S-2 BASSA (dichiarata): un filo ancora vivo dopo `chiudi` può riaprire una sessione che resta aperta.
- R-1010S-1, R-1011SM-1 (dichiarate): reset dopo l'avvio del turno; tetto di 20 aperture all'ora condiviso.
- atexit non gira con SIGTERM non gestito o kill (dichiarato).
- Non verificato: comportamento sul Mac (launchd, sonno, browser vero).

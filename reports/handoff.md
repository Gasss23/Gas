# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-18 — Server voce: riserve basse dei token di sessione (#496)

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #498 (https://github.com/Gasss23/Gas/pull/498) secondo CLAUDE.md §10. Il merge autonomo esteso richiede, per le fette di sicurezza (token), il secondo passaggio OK di M1.

---

## §1 SCOPE & ESITO FETTE

- **Fetta 1 — Scadenza su orologio (bot #496 V-1 su 05a03a25)**: `FATTA`
- **Fetta 2 — Sessione chiusa ricordata come revocata (bot #496 V-1 su 91e76beb, R-999S-2, R-1005S-1)**: `FATTA`
- **Fetta 3 — Sessioni vive mai fatte uscire (verifica esterna #496)**: `FATTA`
- **Fetta 4 — Tetto alle aperture, endpoint e rollout dichiarati (secondo passaggio di M1)**: `FATTA`
- **Fetta 5 — Stato azzerato in testa, test e cosmetiche (bot #496 V-4)**: `FATTA`
- **Fail-closed fuori da 127.0.0.1 riprovato con le sessioni**: `SALTATA — le sessioni non toccano quel ramo; riserva registrata`

---

## §2 GIT DIFF --STAT (sessione)

BASE = 254ad878 (merge-base con main dopo il merge della #500 nel ramo).

```
 .claude/agents/memoria_revisore.md |   6 ++++++
 modules/voice/server.py            |  77 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++---------------
 reports/diff_sessione.md           |  23 +++++++++++++++++------
 reports/handoff.md                 | n/d
 reports/proposta_voce_sicura.md    |   3 ++-
 reports/stato_progetto.md          |   9 +++++----
 reports/ultimo_report.md           |  34 +++++++++++++++++++++++++---------
 tests/test_unit_voice_server.py    | 149 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++----------
```

NB: la riga di `reports/handoff.md` porta `n/d` (il suo conteggio non è misurabile mentre si scrive) e la riga di totale è tolta (regola «n/d», decisione dell'operatore del 2026-10-24).

## §3 GIT LOG --ONELINE (sessione)

```
33578050 Merge origin/main (#500) in claude/voce-sessione-basse
797c7a59 docs(fine-task): handoff e report della #498 dopo i merge di main (#497, #493)
c345217c Merge origin/main (#493) in claude/voce-sessione-basse
d594d2c2 docs(fine-task): handoff della #498 dopo il merge di main (#497)
ba0ea30a Merge origin/main (#497) in claude/voce-sessione-basse
cb16e8a2 docs(fine-task): report della fetta riserve basse dei token di sessione, PR #498
0b5e280c fix(voce): revoca che non rivive con l'orologio indietro, finestra delle aperture, «chiudi tutte» azzera il tetto (R-1005S-1/2/3)
c41b6ecf chore(revisore): memoria review #1007 — APPROVATO CON RISERVE
fe4a9283 fix(voce): riserve basse della #496 nel server voce: scadenza su orologio, sessione chiusa ricordata, sessioni vive mai fatte uscire, tetto alle aperture
b81e6070 chore(revisore): memoria review #1005 — APPROVATO CON RISERVE
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione. d594d2c2 conteneva solo `reports/stato_progetto.md` (handoff e report rimasti fuori per un comando bloccato dal gate): li ha portati 797c7a59.

## §4 VERDETTO DEL REVISORE (per commit motore)

Commit fe4a9283 (`modules/voice/server.py`, `tests/test_unit_voice_server.py`): review #1005-S. Commit 0b5e280c (delta che chiude R-1005S-1/2/3): review #1007-S.

Review #1005-S:

## VERDETTO: APPROVATO CON RISERVE

Review #1005-S. Ho esaminato il diff staged sul ramo `claude/voce-sessione-basse`, sopra 1ec9cf8e: 4 file, +133/−25, sha256 del diff 7d9688fb. Il worktree coincide con l'indice.

Letture obbligatorie fatte: CLAUDE.md §5, `reports/stato_progetto.md` (voci #496 e ramo) e `.claude/agents/memoria_revisore.md`.

**Elementi del diff esaminati**
- `modules/voice/server.py:687` — `_ora_sessioni()` restituisce `time.time()`. Ho guardato il rischio dell'orologio spostato. All'indietro allunga la sessione (dichiarato) **e fa rivivere le revoche** (R-1005S-1, sotto). In avanti accorcia la sessione o la dimentica: prudente. Esito: riserva.
- `modules/voice/server.py:982` — tetto di 20 aperture all'ora. Ho guardato se la memoria può crescere: no, la lista resta sotto `_APERTURE_ORA` perché il rifiuto arriva prima dell'aggiunta. La copia viene sempre riassegnata sulla classe e mai modificata sul posto, quindi niente fuga sulla `VoiceHandler` base. Il server è single-thread (`modules/voice/server.py:1987`, HTTPServer senza ThreadingMixIn), quindi niente race. Il 429 non conta per il blocco dell'IP (test con MAX_FALLITI=2). Esito: ok, con due riserve (R-1005S-2 e R-1005S-3).
- `modules/voice/server.py:991` — con 32 sessioni vive la nuova riceve 429. Il ciclo che segue (`modules/voice/server.py:998`) toglie il minimo: con meno di 32 vive, il minimo è sempre una scaduta o una chiusa. Il mutante «esce la max» viene ucciso. Esito: ok.
- `modules/voice/server.py:1020` — una sessione chiusa resta ricordata con valore = adesso. «chiuse» conta solo le vive, anche col token lungo. Esito: ok, salvo R-1005S-1.
- `modules/voice/server.py:852` — lo stato della richiesta si azzera prima di ogni uscita, anche con header malformato. Esito: ok (mutante ucciso).
- `tests/test_unit_voice_server.py:3007` — test R-999S-1 (secondo client che riapre, poi 3 tentativi col token scaduto: tutti 401). Esito: ok.
- `reports/proposta_voce_sicura.md:46` — dichiarati il limite «token di sessione valido su ogni endpoint» e il piano di rollout in 4 passi. Esito: ok.

**Esecuzione**
- Suite voice_server: 267 passati, 0 falliti (295 s).
- Mutanti: 12 eseguiti, 10 uccisi (vive piene, tetto `>`, aperture non aggiunte, finestra infinita, chiudi = cancella, chiudi tutte conta tutte, azzeramento dopo l'header, monotonic, niente giorno di ricordo, esce la max).
- Mutanti vivi:
  - «chiudi singola già chiusa» (`k in sessioni`): equivalente, perché `_sessione` viene impostata solo per una sessione viva.
  - Conteggio «attive» nel log: cosmetico.
- Il file è stato ripristinato (cmp ok).

**Riserve (tutte BASSE)**
- **R-1005S-1 BASSA, regressione del diff:** una sessione REVOCATA torna valida se l'orologio va indietro. Sonda: chiudi tutte, poi orologio −5 s, poi il token revocato riceve **200**. Prima del diff la revoca cancellava il token, quindi non succedeva.
  - La finestra dura quanto il passo indietro dell'orologio. Serve che chi ha rubato il token agisca proprio in quella finestra.
  - Correzione semplice: segnare le chiuse con un flag o in un insieme a parte (oppure valore negativo), non con «adesso».
  - Consiglio di chiuderla nello stesso ramo: la revoca è proprio la misura d'emergenza dopo una fuga del token.
- **R-1005S-2 BASSA:** a `modules/voice/server.py:982` il filtro non ha `0 <=`. Con l'orologio indietro di un giorno, le 20 aperture restano «recenti» per un giorno più un'ora. Sonda: 429 dopo −1 giorno.
- **R-1005S-3 BASSA:** il tetto è globale, non per IP, e «chiudi tutte» non lo azzera (resta solo il riavvio del server). Un client che riapre a raffica (per esempio una sessione a ogni caricamento della pagina, o l'ascolto H24 riavviato in loop) chiude fuori tutti per fino a 1 ora. Con `GAS_VOICE_SOLO_SESSIONE=1` la voce è giù. Va scritto nel passo (2) del piano di rollout: i client riusano la sessione e riaprono solo al 401.
- **Cosmetiche:** commenti non più veri a `modules/voice/server.py:676` («piena → esce quella che scade per prima») e `modules/voice/server.py:738` («scadenza (monotonic)»).

Wall of Shame: nessuno slicing della history e nessuna simulazione di tool (il diff non tocca kernel né provider). Guardrail (10 iterazioni, 8k, `_get_window`) non toccati.

**Rischio escluso:** non ho verificato il comportamento reale dell'orologio di macOS in sospensione e dopo le correzioni NTP, perché in dev non si riproduce: le sonde usano un orologio finto via monkeypatch. Non ho rilanciato la suite del kernel né la suite completa. Non ho riletto il diff di `reports/stato_progetto.md` oltre le voci della #496.

**Memoria:** riga #1005-S e una lezione nuova (orologio contro marcatori «scaduto = adesso») aggiunte a `/home/user/Gas/.claude/agents/memoria_revisore.md` e committate (b81e6070, solo quel file; l'indice staged è intatto).

Se correggi R-1005S-1 e R-1005S-2 nel ramo, serve una nuova review del delta prima del commit.

Review #1007-S:

## VERDETTO: APPROVATO CON RISERVE

**Review #1007-S**: il delta che chiude le riserve della #1005-S va bene. Le tre riserve BASSE sono chiuse e la suite voice_server passa (271/0). Resta una riserva BASSA: un test che manca.

Diff esaminato: delta staged su `claude/voce-sessione-basse` sopra fe4a9283 (3 file, +76/−7, sha256 1d03ace6, worktree = indice). Prima ho riletto CLAUDE.md §5, le voci #496 di `reports/stato_progetto.md` e `.claude/agents/memoria_revisore.md`.

**Elementi del diff esaminati**
- `modules/voice/server.py:1029` — una sessione chiusa ora vale `-adesso`. Rischio esaminato: che una sessione revocata torni viva se l'orologio va indietro. Con `adesso` positivo, `-t > adesso` è sempre falso, quindi resta chiusa e chi la riusa riceve 401 «sessione scaduta», che non conta per il blocco dell'IP. Il test `tests/test_unit_voice_server.py:3096` copre il caso con −5 s e il mutante «chiusa = +adesso» viene ucciso. Esito: ok, R-1005S-1 chiusa.
- `modules/voice/server.py:991` — finestra delle aperture `0.0 <= adesso - t < 3600.0`. Con l'orologio indietro, le aperture «nel futuro» si perdono per sempre (la lista filtrata viene riassegnata), quindi il tetto riparte da zero. Va bene: l'orologio non lo controlla un attaccante. Mutante «senza 0 <=» ucciso. Esito: ok, R-1005S-2 chiusa.
- `modules/voice/server.py:1035` — «chiudi tutte» col token lungo azzera le aperture. Rischio esaminato: un aggiramento del tetto con «apri 20, chiudi tutte, ripeti». La memoria resta limitata a 32 sessioni (le chiuse escono per prime) e chi ha il token lungo può già fare tutto, quindi il rischio è teorico. Mutante «niente azzeramento» ucciso. Il piano di rollout in `reports/proposta_voce_sicura.md:46` ora dice che i client riusano la sessione e riaprono solo al 401. Esito: ok, R-1005S-3 chiusa.
- `modules/voice/server.py:687` e `modules/voice/server.py:998` — `_ricordo_fino` usa `abs` per tenere a memoria una sessione chiusa ancora un giorno dalla chiusura. Esito: riserva, vedi R-1007S-1.

**Mutanti: 6 eseguiti, 3 uccisi, 3 vivi**
- «senza abs» e «chiusa = -inf»: vivi, vedi R-1007S-1.
- «azzera le aperture anche con un token di sessione»: vivo, ma teorico, perché un token di sessione non può aprire sessioni.
- Il file del server è stato ripristinato dopo le prove (cmp ok, worktree pulito).

**Riserve**
- **R-1007S-1 BASSA (manca un test)**: senza `abs` in `_ricordo_fino`, alla prima apertura successiva le sessioni chiuse verrebbero dimenticate. Chi riusa quel token tornerebbe a contare per il blocco dell'IP: è la regressione di R-999S-2 sulle chiuse. Il codice di oggi è corretto, ma nessun test se ne accorgerebbe. Test suggerito: chiudere A, aprire B, poi riusare A con `GAS_VOICE_MAX_FALLITI=2` tre volte e aspettarsi sempre 401 «scaduta», mai 429.
- **COSMETICA**: quando la memoria è piena, tra le sessioni chiuse esce per prima quella chiusa più di recente. `min` sui valori negativi inverte l'ordine; il commento dice «escono per prime» e questo resta vero.

**Rischi esclusi**
- Non ho verificato l'orologio reale di macOS (sospensione, correzioni NTP): non si riproduce in dev, le sonde usano un orologio finto.
- Non ho rilanciato la suite del kernel né la suite completa.

Wall of Shame e guardrail: il delta non tocca kernel, provider, history, `_get_window` né i tetti.

**Memoria**: aggiunte la riga #1007-S e una lezione (lo stato codificato nel segno di un valore inverte l'ordine di min/max) in `/home/user/Gas/.claude/agents/memoria_revisore.md`, committate in c41b6ecf (solo quel file; il diff staged resta intatto).

Il verdetto #1005-S è stato consegnato prima di questo: questo è il verdetto del delta.

Commit ba0ea30a (merge di origin/main 6fe062ed, la #497, nel ramo): review #1009-S-merge, verdetto integrale:

## VERDETTO: APPROVATO CON RISERVE

Review #1009-S-merge. È il merge in corso di origin/main 6fe062ed (la #497, firme a voce) nel ramo `claude/voce-sessione-basse` (PR #498, HEAD cb16e8a2, base 1ec9cf8e). Ho lavorato solo nel worktree wt498 e non ho toccato /home/user/Gas. Ho letto CLAUDE.md, le sezioni rilevanti di reports/stato_progetto.md e la coda della memoria.

**Elementi esaminati**
- `modules/voice/server.py:979` — `_apri_sessione` (tetto di aperture, 429 quando le sessioni vive sono piene), portato dal ramo. Rischio: che il merge abbia perso o mescolato codice della #498. Lo staged contro HEAD dà diff vuoto, il file è identico al ramo — **ok**.
- `modules/voice/server.py:688` — `_ricordo_fino` (fino a quando si ricorda una sessione scaduta o chiusa). Rischio: che vada in conflitto con la #497, che usa lo stesso modulo. La #497 non tocca server.py. Le uniche cose che bot.py importa dal server (`_USO_FORTE_PARLATO`, `cervello_voce`, `istruzione_turno_voce`, `parte_parlata`, vedi `modules/telegram/bot.py:1509` e `modules/telegram/bot.py:1607`, citazioni di contesto) la #498 non le tocca — **ok**.
- `tests/test_unit_voice_server.py:2961` — `test_chiudi_una_sessione_o_tutte`, portato dal ramo. Lo staged contro HEAD dà diff vuoto, e i test passano dopo il merge — **ok**.
- `modules/telegram/bot.py:1460`, `tests/test_unit_telegram_voce.py` e `reports/design_cancello.md` — portati da main. Lo staged contro 6fe062ed dà diff vuoto per tutti e tre — **ok**.
- Nessun file di codice è toccato da entrambi i lati: dal merge-base 1ec9cf8e il ramo tocca server.py e il suo test, main tocca bot.py e il suo test. I file in comune sono solo report e memoria — **ok**.
- `reports/stato_progetto.md:107` — regola 3 di lavoro_parallelo, verificata per singola riga:
  - in «PR aperte» tolte le righe #495 e #497;
  - tenuta la riga #498;
  - tenuta la riga riserve della #496 del ramo, più aggiornata; dice «mergiata», quindi R-1006VM-1 è chiusa;
  - aggiunta la riga di riserve BASSE della #497, che corrisponde a quanto registrato in memoria (#1001–#1006-VOCE): IPv6 e forme senza «:», commenti «non inoltrato», righe vuote nei test.
  - handoff, ultimo_report e diff_sessione sono quelli del ramo: nessuna differenza contro HEAD.
  - Nessun marcatore di conflitto, `git diff --cached --check` pulito — **ok, con una riserva cosmetica (sotto)**.
- `.claude/agents/memoria_revisore.md` — rispetto a main aggiunge solo #1006-VOCE-merge, #1005-S e #1007-S (con le loro due lezioni). Rispetto a HEAD aggiunge solo #1001..#1004-VOCE e #1006-VOCE-merge. Nessuna riga duplicata — **ok**.
- Test: `tests/test_unit_voice_server.py` e `tests/test_unit_telegram_voce.py` danno **434 passed, 0 failed** (305 s) — **ok**.
- Nel testo nuovo non ci sono IP che non siano di loopback: la riga della #497 descrive le forme a parole, e l'unico IP è 127.0.0.1, già presente nella riga della #496.

**Riserve**
- **R-1009SM-1, COSMETICA**: in `reports/stato_progetto.md` la riga «Ultimo aggiornamento» è ferma al 17-12, e #496/#497 non sono nell'elenco delle mergiate in testa a «PR aperte». Le loro righe di riserve dicono comunque «mergiata il 18-12». Si può sistemare nel fine-task della #498.

**Cosa non ho verificato**
- La suite completa (kernel, CRM, bot e il resto): ho eseguito solo i due file di test dei moduli toccati dal merge. Il resto non cambia rispetto alle due teste, già verificate.
- Il testo esatto delle riserve della #497 rispetto ai commenti del bot e della verifica esterna su GitHub: l'ho confrontato solo con la memoria del revisore, non con l'API.
- Il comportamento sul Mac del server voce: non è riproducibile qui.

**Memoria e stato del worktree**
- Ho aggiunto la riga contatore #1009-S-merge in coda a `/tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/wt498/.claude/agents/memoria_revisore.md` e l'ho messa in staging, così entra nel commit del merge.
- Non ho eseguito `commit_memoria_revisore.sh`: durante un merge il `commit -o` non è possibile.
- L'hash del diff staged citato nella riga (c4980ab7) è stato calcolato prima di aggiungere la riga di memoria.
- Nessun mutante nel worktree, nessun commit fatto.
- Nessuna lezione nuova.

Commit c345217c (merge di origin/main 0cae26ae, la #493, solo report e memoria): nessun file del perimetro di review, revisore non richiesto.

Commit 33578050 (merge di origin/main 254ad878, la #500, solo `reports/stato_progetto.md`): nessun file del perimetro di review, revisore non richiesto.

## §5 DELTA TEST DEL MOTORE

- Nessuna modifica a `gas.py` né ai test del kernel; la suite del kernel non è stata rieseguita (il diff tocca solo il server voce).
- Dopo il merge della #497 (review #1009-S-merge): `tests/test_unit_voice_server.py` + `tests/test_unit_telegram_voce.py` 434 passed, 0 FAIL.
- `tests/test_unit_voice_server.py`: 271 passed sul diff finale (263 su main), 0 FAIL.

## §6 STATO CI

Run sul branch al momento della scrittura (`gh api repos/Gasss23/Gas/actions/runs?branch=claude/voce-sessione-basse`):

```
50202618773 verifica-bot 797c7a59 completed success
50202615997 CI 797c7a59 completed success
50199386737 verifica-bot d594d2c2 completed success
50199383885 CI d594d2c2 completed success
50196752941 verifica-bot cb16e8a2 completed success
50196734765 verifica-bot cb16e8a2 completed skipped
50196731684 CI cb16e8a2 completed success
50196652413 verifica-bot 0b5e280c completed skipped
50196642878 CI 0b5e280c completed failure
```

- 0b5e280c: CI failure (handoff non ancora aggiornato, prima del fine-task); chiusa da cb16e8a2 (CI e verifica-bot success).
- ba0ea30a e d594d2c2: pushati insieme, run su d594d2c2 (CI e verifica-bot success); nessuna run propria su ba0ea30a.
- c345217c e 797c7a59: pushati insieme, run su 797c7a59 (CI e verifica-bot success; bot APPROVATO CON RISERVE, solo BASSE).
- 33578050 (merge della #500) e commit di fine-task: run non ancora disponibili alla scrittura dell'handoff.

## §7 RISERVE APERTE

- R-1009SM-1 COSMETICA (merge della #497): «Ultimo aggiornamento» e mergiate in stato_progetto non aggiornati; chiusa in questo commit di fine-task.

- R-1007S-1 BASSA: manca il test che riusa una sessione chiusa dopo una nuova apertura (mutante «senza abs» vivo).
- COSMETICA #1007-S: a memoria piena, tra le chiuse esce per prima quella chiusa più di recente.
- R-999S-2 ridotta (dalla #496): dopo un riavvio del server o oltre il giorno di ricordo i token vecchi tornano a contare per il blocco.
- Fail-closed fuori da 127.0.0.1 non riprovato con le sessioni (secondo passaggio di M1 sulla #496).

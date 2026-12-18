# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-18 — Firme a voce: riserve basse dopo la #495 (inoltri, firma di un altro membro, filtro del testo)

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #497 (https://github.com/Gasss23/Gas/pull/497) secondo CLAUDE.md §10. Il merge autonomo esteso (PR #492) richiede, per le fette di sicurezza, il secondo passaggio OK di M1 su questa PR.
2. PR #496 (token di sessione del server voce): secondo passaggio di M1 OK; la mergia M1 con la regola nuova.

---

## §1 SCOPE & ESITO FETTE

- **Fetta 1 — Inoltri non chiudono la firma (secondo passaggio di M1 sulla #495)**: `FATTA`
- **Fetta 2 — Firma di un altro membro mai sovrascritta (bot #495 su 8161a4cd V-2)**: `FATTA`
- **Fetta 3 — Filtro del testo: IP, «esempio_.it», lettere accentate ammesse**: `FATTA`
- **Fetta 4 — Commenti, test del ripiego, scelta sulla domanda «sì» in design §4g**: `FATTA`
- **IPv6 nudi**: `DEFERITA — limite teorico dichiarato (#1001-VOCE)`
- **Riserve basse della #496** (anche quelle del secondo passaggio di M1): `DEFERITA — dopo il merge della #496, per non creare conflitti`

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |   5 +++++
 modules/telegram/bot.py            |  70 +++++++++++++++++++++++++++++++++++++++++++++++++++-------------------
 reports/design_cancello.md         |  24 +++++++++++++-----------
 reports/diff_sessione.md           |  30 ++++++++++++++++++------------
 reports/handoff.md                 | n/d
 reports/stato_progetto.md          |   2 +-
 reports/ultimo_report.md           |  46 +++++++++++++++++-----------------------------
 tests/test_unit_telegram_voce.py   |  82 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
```

NB: la riga di `reports/handoff.md` porta `n/d` (il suo conteggio non è misurabile mentre si scrive) e la riga di totale è tolta (regola «n/d», decisione dell'operatore del 2026-10-24). Base: merge-base con main dopo il merge di main nel ramo (83df60eb).

## §3 GIT LOG --ONELINE (sessione)

```
3860c17b Merge remote-tracking branch 'origin/main' into claude/voce-firme-basse2
3d1eefb4 docs(fine-task): report della fetta riserve basse dopo la #495, PR #497
5429d31f fix(voce): esempi di IP di loopback nel commento e nel test del filtro (gate IP), review #1003-VOCE
d3988f0f chore(revisore): memoria review #1003 — APPROVATO
0c4a87e5 fix(voce): riserve basse dopo la #495: inoltri che non chiudono la firma, firma di un altro mai sovrascritta, filtro del testo
e279e411 chore(revisore): memoria review #1002 — APPROVATO
86ff6563 chore(revisore): memoria review #1001 — APPROVATO CON RISERVE
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione. 3860c17b è il merge di origin/main (con la #488) nel ramo, fatto per togliere il conflitto della PR.

## §4 VERDETTO DEL REVISORE (per commit motore)

Commit 0c4a87e5 (`modules/telegram/bot.py`, `tests/test_unit_telegram_voce.py`): verdetti #1001-VOCE e #1002-VOCE. Commit 5429d31f (esempi di IP di loopback chiesti dal gate IP): verdetto #1003-VOCE.

Il verdetto #1001-VOCE originale conteneva un esempio a quattro numeri separati da punti che il gate IP di `fine_task_finale.sh` rifiuta: qui sotto c'è la versione RIEMESSA dal revisore (stesso esito e stessi contenuti, esempio scritto a parole). L'originale è riassunto nella riga #1001-VOCE della memoria del revisore (commit 86ff6563).

Review #1001-VOCE (riemessa):

## VERDETTO: APPROVATO CON RISERVE

**#1001-VOCE** — 2026-12-17 — diff staged su `claude/voce-firme-basse2`, base 3cd44faf: 4 file, +119/−31, sha256 che comincia con 83dedb91. La copia di lavoro era uguale all'indice e l'ho ripristinata dopo i mutanti. Letture fatte: CLAUDE.md (sezione 5), `reports/stato_progetto.md` (righe 70 e 101), la mia memoria fino a #1000-VOCE.

**Cosa ho guardato nel diff**
- `modules/telegram/bot.py:1035` — nel ramo «niente testo» (foto, sticker, vocale modificato) `togli_di` scatta solo con `_comandi_dal_mittente`. Rischio: un inoltro dell'operatore chiude la sua firma. Esito: ok nel codice, ma nessun test lo copre (mutante M1 vivo, vedi R-1001-1).
- `modules/telegram/bot.py:1050` — vocale non capito, stessa condizione. Esito: riserva, mutante M2 vivo, nessun test con un vocale inoltrato non capito.
- `modules/telegram/bot.py:1062` — testo, stessa condizione. Esito: ok, il mutante M3 lo uccide `test_inoltro_dell_operatore_non_chiude_la_firma` (`tests/test_unit_telegram_voce.py:1214`).
- `modules/telegram/bot.py:1280` — `_FirmeVoce.aperta` legge soltanto, sotto lock, e guarda la scadenza. Esito: ok, ma il mutante M5 (senza scadenza) sopravvive: manca un test con la firma scaduta di un altro membro.
- `modules/telegram/bot.py:1430` — con `comandi_ok` falso la firma non si consuma: `attesa` vale None, quindi nessuna firma è possibile; con una firma aperta la risposta è `_COMANDO_SOLO_TUO`. Esito: ok, mutanti M4 e M11 uccisi. Un inoltro NON può far firmare: con `attesa` None non si arriva mai a `resolve_approval`.
- `modules/telegram/bot.py:1361` — l'offerta non sovrascrive la firma aperta di un altro membro. Esito: ok, mutante M7 ucciso (`tests/test_unit_telegram_voce.py:1228`). M6 (senza «!= mittente») vive ma è quasi equivalente: il vocale non inoltrato di A ha già tolto la sua firma in `_firma_a_voce`.
- `modules/telegram/bot.py:1233` (regex) e `_ACCENTATE_AMMESSE` — IP nudi, «esempio_.it», niente ×, ÷, Ð, ß, Ø. Esito: ok, mutanti M8, M9 e M10 uccisi.

**Punti avversari**
1. Un membro B può impedire ad A la firma a voce: sì, ma per poco. Se B apre la sua firma, ad A restano i bottoni per al più 2 minuti; per ripetere il blocco B deve fare un nuovo turno a voce con un avviso nuovo. In quel caso si torna ai bottoni, che è il ripiego sicuro, ed è meglio di prima, quando B sovrascriveva la firma di A in silenzio.
2. Un inoltro non può far firmare (vedi sopra).
3. L'italiano comune passa: «Più tardi richiamo, perché è già lì», «È arrivata la mail di Niccolò», «L'offerta costa 1.000 € (sconto 10%)», «alle 10.30.45», «Gesù», «Jürgen», «Ça va». Vanno ai bottoni, per prudenza: «Versione uno.due.tre.quattro» (quattro numeri separati da punti, presi come IP), «Ålesund», «São Paulo», «p.es.» (quest'ultimo andava ai bottoni già prima, non è una regressione).

Mutanti eseguiti sul codice mutato: 11, di cui 7 uccisi. Vivi M1, M2, M5 e M6 (quasi equivalente).

**Riserve**
- **R-1001-1 BASSA (test)**: mancano i test dell'inoltro dell'operatore nei rami «niente testo» (foto con `forward_date`) e «vocale non capito», e il test della firma scaduta di B che non deve bloccare A. È una ricaduta di R-998-1.
- **COSMETICA**: se l'operatore inoltra un suo vocale mentre ha una firma aperta, all'offerta `mittente` vale None e il messaggio dice «di un altro membro della chat».
- **BASSA teorica**: gli IPv6 nudi («fe80::1») passano il filtro.

**Cosa non ho verificato**: non ho rilanciato la suite del kernel, che restava al chiamante. Non ho verificato come Telegram manda davvero gli inoltri nei gruppi (non si può riprodurre qui); ho controllato solo che basti la presenza di una chiave di inoltro (`modules/telegram/bot.py:1207`).

Review #1002-VOCE:

## VERDETTO: APPROVATO

**#1002-VOCE**: controllata solo la parte cambiata rispetto alla #1001-VOCE. Il diff staged su `claude/voce-firme-basse2` è di 4 file (+147/−31) e il suo sha256 comincia con 90128e40. Hai scritto +151, ma `git diff --cached --stat` dà +147. La copia di lavoro coincide con l'indice anche dopo le prove dei mutanti.

**R-1001-1 è chiusa.** Ho rieseguito sul codice mutato i mutanti M1, M2 e M5 della #1001, e anche M7: i nuovi test li fanno fallire tutti e quattro. La cosmetica del messaggio «di un altro membro» è chiusa nel codice, ma nessun test la controlla (vedi riga 1362 sotto).

Righe controllate:
- `tests/test_unit_telegram_voce.py:1267`: prova la foto inoltrata e il vocale inoltrato non capito dall'operatore (la trascrizione finta solleva `RuntimeError`); la firma resta aperta e si firma dopo. Rischio controllato: che il test non tocchi davvero i rami «niente testo» e «vocale non capito». Esito ok: M1 (controllo tolto dal ramo `modules/telegram/bot.py:1035`) e M2 (tolto da `modules/telegram/bot.py:1050`) falliscono, 1 failed su 163.
- `tests/test_unit_telegram_voce.py:1278`: una firma di B già scaduta non blocca l'offerta ad A. L'orologio è finto tramite monkeypatch su `time.monotonic`, che viene ripristinato alla fine del test. Esito ok: M5 (la funzione `aperta` senza controllo della scadenza, `modules/telegram/bot.py:1280`) fallisce.
- `modules/telegram/bot.py:1362`: il controllo «firma di un altro membro» scatta solo se `_id_intero(mittente)` è vero. Rischio controllato: che lasci passare una sovrascrittura. Esito ok: con `mittente` None (un inoltro) la firma non può aprirsi comunque, perché lo impedisce `_id_intero` più sotto (`modules/telegram/bot.py:1368`), quindi non si sovrascrive niente. M7 (controllo tolto del tutto) fallisce ancora.

Mutanti che restano vivi, entrambi cosmetici:
- M6, cioè senza «!= mittente»: quasi equivalente.
- «Senza `_id_intero`» alla riga 1362: la correzione cosmetica non ha un test, ma l'unico effetto è il testo del messaggio.

Note cosmetiche:
- Tre righe vuote prima del nuovo `@pytest.mark.parametrize` (`tests/test_unit_telegram_voce.py:1260`).
- IPv6 nudi: limite teorico dichiarato, d'accordo.

**Cosa NON ho verificato:**
- La suite del kernel, che resta a te. Il delta tocca solo `bot.py` e i test della voce, e `telegram_voce` dà 163 passed.
- Quali campi di inoltro manda davvero Telegram: non si può riprodurre qui.

**Memoria:** ho aggiunto la riga #1002-VOCE in `/home/user/Gas/.claude/agents/memoria_revisore.md` e l'ho committata con lo script (commit e279e411), senza lezioni nuove. L'indice staged è intatto. Resta da correggere a fine task la frase «Riga NON salvata» nella riga #1001-VOCE: quella riga era già stata committata (86ff6563).

Review #1003-VOCE:

## VERDETTO: APPROVATO

**#1003-VOCE** — 2026-12-18 — delta su #1002-VOCE chiesto dal gate IP di `fine_task_finale.sh`. Diff staged su `claude/voce-firme-basse2`: 2 file, +2/−2, sha256 che comincia con 7f5b425a. La copia di lavoro differisce dall'indice solo per i report di sessione.

- `modules/telegram/bot.py:1234` — l'esempio nel commento di `_INDIRIZZO_RE` ora è l'IP di loopback al posto di un IP privato. Rischio: che cambi anche la regex. Esito ok: la regex alla riga successiva (`modules/telegram/bot.py:1235`) è identica a quella della #1001/#1002.
- `tests/test_unit_telegram_voce.py:1249` — il caso «server 127.0.0.1 giù» prende il posto di quello con l'IP privato. Rischio: che il caso non provi più il ramo IP. Esito ok: `testo_avviso_dicibile` dà None, e la stessa regex senza il ramo IP NON lo prende (provato: False). Il mutante M8 resta quindi ucciso dal solo ramo IP.
- Suite `telegram_voce`: 163 passed sull'albero attuale.

Cosa non ho verificato: non ho rilanciato `fine_task_finale.sh`, che resta al chiamante. Non ho rilanciato la suite del kernel, perché il delta tocca un commento e un dato di test della voce.

Merge 3860c17b (origin/main con la #488 dentro il ramo), review #1004-VOCE-merge RIEMESSA dal revisore (stesso esito e contenuti, con le citazioni dei file del diff della sessione chieste dal gate B; la prima versione, con citazioni solo di file di main, è riassunta nella riga #1004-VOCE-merge della memoria del revisore):

## VERDETTO: APPROVATO

Review **#1004-VOCE-merge** (riemesso dopo il commit del merge 3860c17b, con le citazioni del diff della sessione 83df60eb..HEAD): merge di origin/main 83df60eb (la #488, «prova M1») dentro `claude/voce-firme-basse2` (PR #497, HEAD prima del merge 3d1eefb4, base comune 3cd44faf).

Elementi esaminati:
1. `modules/telegram/bot.py:1200` — `_comandi_dal_mittente`, il controllo che fa chiudere la firma a voce solo ai comandi del mittente (codice della #497). Rischio esaminato: che la risoluzione del merge alteri il file del ramo o lo mescoli col codice di main. `git diff 3d1eefb4 HEAD -- modules/telegram/bot.py` è vuoto: il file resta quello della #497. — ok
2. `modules/telegram/bot.py:1243` — classe `_FirmeVoce`: firma aperta in sola lettura e con scadenza. Rischio esaminato: sovrapposizione con la #488. Il bot usa il sottofondo solo tramite `controllo_in_sottofondo` (`modules/telegram/bot.py:737`), e la #488 non lo tocca: i suoi blocchi cambiati sono `_esegui`, `_riprese_max` e `_nota_piano` di `modules/sottofondo/__init__.py`. Nessun file di codice è toccato da entrambi i lati. — ok
3. `tests/test_unit_telegram_voce.py:1267` — test degli inoltri dell'operatore (foto e vocale non capito) che non chiudono la firma. Rischio esaminato: test del ramo persi o cambiati nel merge. Il diff contro 3d1eefb4 è vuoto. — ok
4. `gas.py:6338` e `modules/sottofondo/__init__.py:24` (contesto, codice della #488): rispetto a origin/main il diff era vuoto nell'indice del merge, quindi il codice entra identico. Il cap delle 10 iterazioni non è toccato. Lo stesso vale per `tests/test_unit_kernel.py`, `tests/test_unit_sottofondo.py` e `reports/roadmap.md`. — ok
5. `reports/stato_progetto.md:153` — regola 3 di `reports/lavoro_parallelo.md`: R-991R7-1..4, R-993R7M-1/2 e R-1003R7M-1/2 ci sono tutte, come in origin/main. Rispetto a main l'unica differenza è in «PR aperte»: la riga #495, già mergiata, sostituita dalla #497. Le righe #490/#491/#494 ci sono e non ci sono marcatori di conflitto. — ok
6. `.claude/agents/memoria_revisore.md:2394` — memoria uguale a quella di main più le righe #1001..#1004-VOCE in coda. Le righe #991-R7…#1003-R7-merge di main sono intatte. — ok

Prove:
- Suite del sottofondo e della voce: 402 passati, 0 falliti.
- Suite del kernel non rieseguita. Non serve: `gas.py` e `tests/test_unit_kernel.py` sono identici a origin/main e il ramo non tocca il kernel.

Rischio escluso:
- Non ho verificato l'esito della CI di main sulla #488, né lo stato via API delle PR #490/#491/#494: in questo merge sono solo testo dei report.
- I report di sessione tenuti dal lato del ramo (`reports/handoff.md`, `reports/ultimo_report.md`, `reports/diff_sessione.md`) li ho controllati solo per i marcatori di conflitto, non nel contenuto.

## §5 DELTA TEST DEL MOTORE

- `tests/test_unit_kernel.py`: 1396 PASS, 0 FAIL (eseguita sul primo diff della fetta; i delta dopo toccano un controllo di `_offri_firma_a_voce`, un commento e i test della voce). Righe reali:

```
[PASS] T127a round-trip: a finestra contaminata l'avviso va alla firma e il bot lo rilegge per la firma a voce
[PASS] T127b «Procedi» a voce: firmata dall'operatore ammesso, eseguita una volta con gli argomenti salvati, esito nella storia
[PASS] T127c write_file alla firma: solo bottoni, «Procedi» a voce non firma
=== RIEPILOGO: 1396 PASS, 0 FAIL ===
```

- `tests/test_unit_telegram_voce.py`: 163 passed sul diff finale (147 su main).
- Nessun FAIL.

## §6 STATO CI

Run sul branch al momento della scrittura (`gh api repos/Gasss23/Gas/actions/runs?branch=claude/voce-firme-basse2`):

```
50188757428 verifica-bot 3d1eefb4 completed success
50188746372 verifica-bot 3d1eefb4 completed skipped
50188742247 CI 3d1eefb4 completed success
50188119492 verifica-bot 0c4a87e5 completed skipped
50188113662 CI 0c4a87e5 completed failure
```

- 3d1eefb4 (fine-task precedente): CI (unit-suite, handoff-check) e verifica-bot success, controllati via API il 18-12; la PR era però in conflitto con main.
- 0c4a87e5: run CI elencata sopra.
- 86ff6563, e279e411, d3988f0f, 5429d31f: nessuna run propria (pushati insieme a una testa successiva).
- 3860c17b e commit di fine-task: run non ancora disponibile alla scrittura dell'handoff.

## §7 RISERVE APERTE

- BASSA teorica #1001-VOCE: IPv6 nudi passano il filtro del testo letto a voce.
- COSMETICHE #1002-VOCE: mutante M6 («!= mittente») quasi equivalente; il controllo `_id_intero` del messaggio «di un altro membro» senza test; tre righe vuote prima di un `parametrize`.
- R-995-2 BASSA (dalla #489): la firma a voce nel registro è uguale a quella coi bottoni.

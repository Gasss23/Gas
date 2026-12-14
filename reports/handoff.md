# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-13 — Bot Telegram: avvisi di rete ripetuti del giro `getUpdates` taciuti, roadmap §5.5 (PR #474, sotto-chat di M1). Ramo `claude/notte-nome-compito` da main 6486c86c.

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #474 (https://github.com/Gasss23/Gas/pull/474). Numero e URL presi dalla risposta JSON di `gh api -X POST repos/Gasss23/Gas/pulls`. Il merge lo fa M1, secondo CLAUDE.md §10.

---

## §1 SCOPE & ESITO FETTE

Scope dato da M1: la prossima voce utile della roadmap, senza decisioni dell'operatore e senza file delle PR aperte (#468-#473).
- **Fetta 0 — R-224-2, nome del compito con spazio o punto finale**: `SALTATA` — già chiusa nel codice: `_NOME_RE` in `modules/notte/notte.py` accetta solo a-z, 0-9, _ e -. Il ramo ha preso il suo nome.
- **Fetta 1 — Avvisi di rete ripetuti di `getUpdates` taciuti** (`_FiltroRete`): `FATTA`.
- **Fetta 2 — Riga «di nuovo raggiungibile»** (`_rete_tornata` nel giro, a WARNING): `FATTA`.
- **Fetta 3 — Test**, scritti prima del codice: `FATTA`.
- Cosmetica #967 (try esplicito nel filtro): `DEFERITA` — registrata in `reports/stato_progetto.md`.

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |   6 ++++
 modules/telegram/bot.py            |  65 +++++++++++++++++++++++++++++++++++++
 reports/diff_sessione.md           |  24 +++-----------
 reports/handoff.md                 | n/d
 reports/roadmap.md                 |   2 +-
 reports/stato_progetto.md          |   1 +
 reports/ultimo_report.md           |  63 ++++++------------------------------
 tests/test_unit_telegram_voce.py   |  84 ++++++++++++++++++++++++++++++++++++++++++++++++
```

NB: regola «n/d»: il conteggio di `reports/handoff.md` non si può misurare mentre il file si sta scrivendo, quindi la sua riga dice `n/d` e la riga del totale è tolta. Base: `6486c86c5c29789dcef8e8c237f9ea35d16ee904`.

## §3 GIT LOG --ONELINE (sessione)

```
db46db10 fix(telegram): avvisi di rete ripetuti del giro getUpdates taciuti (roadmap §5.5)
bde1e4fd chore(revisore): memoria review #967 — APPROVATO
072547b7 chore(revisore): memoria review #966 — BOCCIATO
d31d503c chore(revisore): memoria review #965 — BOCCIATO
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

Commit nel perimetro: `db46db10` (modules/telegram/bot.py, tests/test_unit_telegram_voce.py). Tre verdetti sullo stesso lavoro, incollati integrali: #965-RETE sulla prima versione (bocciata), #967-RETE sul diff committato (sha256 b4e93f58); #966-RETE sulla seconda versione (bocciata) nell'Allegato A.

### Review #965-RETE (BOCCIATO, prima versione)

## VERDETTO: BOCCIATO

Review #965-RETE: roadmap §5.5, «avvisi di rete del bot a riposo».
- Diff staged su claude/notte-nome-compito sopra 6486c86c: 2 file, +125/−3. Lo sha256 è 3c8ee04b (3c8ee04b61814d0480dfbd8fcaec24e39699cc37079f2a4ac79123dce02e85bb), uguale all'inizio e alla fine della review.
- Letture obbligatorie: CLAUDE.md in contesto; roadmap riga 391; coda della memoria.
- `tests/test_unit_telegram_voce.py` sull'indice esportato: 78 passed.

**Elementi esaminati**
- `tests/test_unit_kernel.py:9190` — T78p, la lista ammessa (via AST) di nomi e attributi per le funzioni raggiunte dal thread della voce (V-2 ve #359, R-727-1). Rischio: la nuova logica di rete entra nel percorso del thread della voce. Esito: **blocco, B-965-1**.
  - Ho estratto il blocco 8957–9201 e l'ho eseguito da solo: FALLISCE sull'indice e PASSA a HEAD.
  - Il percorso è `_invia_risposta_vocale` → `_send_text` → `_tg_post` (`modules/telegram/bot.py:136`, `modules/telegram/bot.py:141`), che ora raggiunge `_avviso_rete` e `_rete_ok` (`modules/telegram/bot.py:90`, `modules/telegram/bot.py:108`).
  - Fuori lista ci sono:
    - i nomi `_avvisi_rete`, `_avvisi_rete_lock`, `_ora_rete`, `AVVISO_RETE_INTERVALLO_S`, `time`, `float`, `sum`, `_avviso_rete`, `_rete_ok`;
    - gli attributi `monotonic`, `info`, `startswith`.
  - La suite del kernel che stai lanciando sarà rossa.
  - Correzione: allargare di proposito le liste di T78p (`_globali_ok78p`, `_attributi_ok78p`; controllare anche R-730-2, cioè ogni nome fidato legato una sola volta). Nel test va scritto perché va bene: il thread della voce tocca solo il dizionario degli avvisi, sotto lock, e il registro; niente update, firme né turni.
- `modules/telegram/bot.py:117` — la riga INFO «di nuovo raggiungibile». Rischio: una riga promessa che in produzione non arriva. Esito: **riserva R-965-1 BASSA**.
  - Il processo configura il registro a WARNING (`basicConfig` in gas.py) e il logger del bot non ha un livello suo, quindi `log.info` si perde e non arriva in gas_debug.log.
  - Se il guasto dura meno di 600 s, il numero di tentativi taciuti non viene mai scritto da nessuna parte.
  - Il test la vede solo perché fa `caplog.set_level("INFO", logger=...)` (`tests/test_unit_telegram_voce.py:640`).
  - Correzione: usare WARNING per quella sola riga, oppure un logger dedicato a INFO come `gas.knowledge`. Poi un test che non imposti il livello del logger.
- `modules/telegram/bot.py:90` — la logica della soppressione. Esito: **ok**.
  - Chiave = metodo + testo; orologio monotono; lock solo sul dizionario, scrittura del registro fuori dal lock.
  - HTTPError resta scritto ogni volta.
  - Nessun altro codice né script dipende dal vecchio testo «Telegram %s URLError» (grep).
  - L'eventuale token in un messaggio d'errore generico c'era già prima: non è una regressione.

**Cosmetiche**
- Gli HTTPError 5xx (502/504, frequenti quando Telegram ha un guasto) vengono ancora scritti a ogni tentativo.
- `_avvisi_rete` non ha un tetto se il testo dell'errore cambia a ogni tentativo.

**Rischi esplicitamente esclusi (non verificati)**
- Della suite completa del kernel ho eseguito solo T78p: possono esserci altri FAIL che non ho visto.
- Comportamento col bot vero e la rete staccata sul Mac: non riproducibile qui.

**Per approvare**: chiudere B-965-1 (liste di T78p allargate con motivazione, T78p verde) e possibilmente R-965-1, poi una nuova review.

Memoria: riga #965-RETE e 2 lezioni aggiunte a `/home/user/Gas/.claude/agents/memoria_revisore.md` e salvate in git da sole (d31d503c). L'indice sotto review non è stato toccato.

Il verdetto #966-RETE (BOCCIATO, seconda versione) sta integrale nell'**Allegato A** dopo il §7: cita righe di `tests/test_unit_telegram_voce.py` della seconda versione, che a HEAD non esistono più, quindi lì non è controllato dal gate B.

### Review #967-RETE (APPROVATO, diff committato)

## VERDETTO: APPROVATO

Review #967-RETE: terzo giro della §5.5.
- Diff staged su claude/notte-nome-compito sopra 072547b7: 2 file, +149/−0. Lo sha256 è b4e93f58 (b4e93f5803ff63c2470040113d5a0d607e10ff59e691651ba45f81a212b37f79), uguale all'inizio e alla fine della review.
- Letture obbligatorie: CLAUDE.md in contesto; coda della memoria (#965, #966).

**Elementi esaminati**
- `modules/telegram/bot.py:105` e `modules/telegram/bot.py:126` — `_FiltroRete`, agganciato al logger del modulo. Rischio: un filtro che tace troppo, o che entra nel percorso del thread della voce. Esito: **ok**.
  - `_tg_post` e la chiamata `getUpdates` del giro sono identici a HEAD.
  - Il filtro agisce solo sui record con `getUpdates` e URLError, «errore» o HTTP ≥ 500 (`modules/telegram/bot.py:94`).
  - Il lock serve solo al dizionario. Il filtro aggiunge il conteggio dei taciuti al record e non scrive nel registro da sé, quindi non c'è rischio di lock annidati.
- Prove sull'indice esportato. Rischio: B-965-1 e B-966-1. Esito: **ok, B-966-1 chiusa**.
  - T78p e T77q, estratti ed eseguiti da soli: PASS.
  - `tests/test_unit_telegram_voce.py` + `tests/test_unit_notte.py`: 359 passed in 5,8 s. I due test di `run_bot` della notte (`tests/test_unit_notte.py:1294`, `tests/test_unit_notte.py:1561`), che nella #966 giravano senza fine, ora escono.
- `modules/telegram/bot.py:129` e `modules/telegram/bot.py:668` — `_rete_tornata`, chiamata solo dopo un `resp` ok. La riga di ritorno è a WARNING, quindi arriva in gas_debug.log. Esito: **ok**.
- `tests/test_unit_telegram_voce.py:640` e `tests/test_unit_telegram_voce.py:649` — i test, con caplog a WARNING globale e senza livello del logger. Esito: **ok**. 9 mutanti su 9 uccisi:
  - filtro non agganciato;
  - metodo non controllato;
  - soglia spostata a 4xx;
  - 5xx non taciuti;
  - conteggio non scritto;
  - intervallo ignorato;
  - tetto tolto;
  - riga di ritorno non chiamata;
  - riga di ritorno senza azzerare.

**Cosmetica**
- Se il filtro sollevasse un'eccezione, uscirebbe da `log.warning` dentro `_tg_post`. Oggi è impossibile con i tre formati fissi; un try nel filtro lo renderebbe esplicito (§9).

**Rischi esplicitamente esclusi (non verificati)**
- La suite completa del kernel è tua ed è in corso: va salvato in git solo con tutto verde. Io ho eseguito solo T78p e T77q.
- Il comportamento col bot vero e la rete staccata sul Mac non l'ho provato.

Memoria: riga #967-RETE aggiunta a `/home/user/Gas/.claude/agents/memoria_revisore.md` e salvata in git da sola (bde1e4fd). L'indice sotto review non è stato toccato.

## §5 DELTA TEST DEL MOTORE

- `tests/test_unit_telegram_voce.py`: 6 test nuovi (da 74 a 80), rossi prima del codice.
- Suite voce come in CI (`test_unit_voice_*`, `test_unit_telegram_voce`): `607 passed in 334.97s`.
- `tests/test_unit_notte.py`: `279 passed in 4.00s`.
- `tests/test_unit_kernel.py` sul diff committato (compresi T77q e T78p):

```
=== RIEPILOGO: 1353 PASS, 0 FAIL ===
exit=0
```

## §6 STATO CI

Run del ramo al momento della scrittura (`gh api …/actions/runs?branch=claude/notte-nome-compito`):

```
49050252066	verifica-bot	completed/cancelled	db46db10
49050251221	verifica-bot	in_progress/null	db46db10
49050248004	CI	in_progress/null	db46db10
```

Mappatura commit → run:
- `db46db10` (commit del motore, testa del primo push): le run elencate qui sopra.
- `d31d503c`, `072547b7`, `bde1e4fd` (memoria del revisore): nessuna run su questo SHA, pushati insieme a `db46db10`.
- commit di fine-task (questo file): run non ancora disponibile alla scrittura dell'handoff.

## §7 RISERVE APERTE

- B-965-1 e B-966-1: chiuse dalla terza versione (#967-RETE APPROVATO).
- R-965-1 (riga di ritorno a INFO, persa col registro a WARNING): chiusa, la riga è a WARNING.
- Cosmetica #967: il filtro non ha un try esplicito; oggi non può sollevare (tre formati fissi). Registrata in `reports/stato_progetto.md`.
- Non provato: il bot vero con la rete staccata sul Mac.

## Allegato A — verdetto #966-RETE sulla seconda versione (superata), integrale

## VERDETTO: BOCCIATO

Review #966-RETE: secondo giro della §5.5.
- Diff staged su claude/notte-nome-compito sopra d31d503c: 2 file, +164/−4. Lo sha256 è 8aef19e3 (8aef19e331a7e80f19c46c3631e0c6dc02df1e92f03b62149d0c3a251964bf7f), uguale all'inizio e alla fine della review.
- Letture obbligatorie: CLAUDE.md in contesto; coda della memoria (#965).

**Elementi esaminati**
- `modules/telegram/bot.py:134` e `modules/telegram/bot.py:665` — la nuova `_tg_post_riposo`, chiamata dal giro al posto di `_tg_post(…, "getUpdates", …)`. Rischio: i test che pilotano `run_bot` sostituendo `_tg_post`. Esito: **blocco, B-966-1**.
  - Quei test usano un `_tg_post` finto che solleva KeyboardInterrupt su `getUpdates` per uscire dal giro. Ora `getUpdates` passa da `_tg_post_riposo`, che apre la connessione da sé: il finto non viene più chiamato, il giro riceve None, dorme 5 s (`modules/telegram/bot.py:670`) e ricomincia.
  - Provato:
    - `tests/test_unit_notte.py:1294` (`test_bot_controlla_le_firme_scadute`) e `tests/test_unit_notte.py:1561` (`test_run_bot_senza_username`) passano a HEAD in 1,3 s;
    - sull'indice girano senza fine: uccisi dopo 45 s, con 9 connessioni vere ad api.telegram.org (rifiutate dal proxy).
  - Stesso schema in T77q (`tests/test_unit_kernel.py:8061`). L'ho letto ma non eseguito: in più cerca `getUpdates` tra le chiamate al finto, quindi fallirebbe anche se uscisse.
  - `test_ctrl_c_durante_la_pausa_dopo_un_errore_chiude_la_coda` (`tests/test_unit_telegram_voce.py:594`) passa solo perché sostituisce `sleep`, ma fa una connessione vera.
  - La suite della notte non risulta lanciata in questo giro.
- `modules/telegram/bot.py:115` — `_avviso_rete` con il tetto di 50 chiavi (`modules/telegram/bot.py:106`). Esito: **ok nel codice**.
  - La soppressione è per testo, con lock. I 5xx vengono taciuti, i 4xx restano scritti ogni volta. La riga di ritorno è a WARNING: R-965-1 è chiusa.
  - `_tg_post` è identico a HEAD, quindi il thread della voce non raggiunge niente di nuovo: B-965-1 è chiusa.
- `tests/test_unit_telegram_voce.py:707` — il controllo sul sorgente «il giro usa `_tg_post_riposo`». Esito: è proprio la scelta che rompe gli altri test.

**Proposta di correzione, che non tocca i file delle PR aperte**: lasciare `_tg_post(base_url, "getUpdates", …)` nel giro e tacere le ripetizioni con un `logging.Filter` sul logger del bot.
- Il filtro agisce solo sui record «Telegram getUpdates» di rete o 5xx, con lo stesso intervallo e lo stesso tetto.
- Nel giro, dopo un `resp` ok, si scrive la riga «di nuovo raggiungibile» leggendo lo stato del filtro.
- Così `_tg_post` resta identico e T78p non cambia. I finti dei test continuano a ricevere `getUpdates`. Il thread della voce non raggiunge il filtro.

**Rischi esplicitamente esclusi (non verificati)**
- T77q e la suite completa del kernel non li ho eseguiti (T77q solo letto).
- Il comportamento col bot vero sul Mac non l'ho visto.

Memoria: riga #966-RETE e 1 lezione aggiunte a `/home/user/Gas/.claude/agents/memoria_revisore.md` e salvate in git da sole (072547b7). L'indice sotto review non è stato toccato.

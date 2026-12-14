# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-11 — Lezioni: caratteri invisibili e a-capo Unicode rifiutati, roadmap §5.4 (PR #472, sotto-chat di M1). Ramo `claude/lezioni-separatori` da main 6486c86c, riallineato a main 8a107ed3 (merge `19c1fcdc`) e poi a f9650465 (merge `433d46a0`).

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #472 (https://github.com/Gasss23/Gas/pull/472). Numero e URL presi dalla risposta JSON di `gh api -X POST repos/Gasss23/Gas/pulls`. Il merge lo fa M1, secondo CLAUDE.md §10.

---

## §1 SCOPE & ESITO FETTE

Scope dato da M1: la prossima voce utile della roadmap, senza decisioni dell'operatore e senza file delle PR aperte (#468-#471). Scelta: §5.4 «Separatori Unicode insoliti non rifiutati nelle lezioni».
- **Fetta 6 — Secondo riallineamento a main f9650465** (#470; richiesta di M1): `FATTA` (merge `433d46a0`, review #969-merge APPROVATO). «PR aperte» dello stato uguali a GitHub.
- **Fetta 5 — Riallineamento a main 8a107ed3** (#473, #474; richiesta di M1): `FATTA` (merge `19c1fcdc`, review #968-merge APPROVATO).
- **Fetta 1 — Rifiuto in scrittura** (`aggiungi_lezione`, categorie Zl, Zp, Cc, Cf, Cs): `FATTA`.
- **Fetta 2 — Lezioni già nel database, una riga sola nel prompt** (`_lezione_una_riga` nel pin e nella riflessione): `FATTA`.
- **Fetta 3 — `gas lezioni lista` mostra i caratteri invisibili** (`_lezione_visibile`, cosmetica #963): `FATTA`.
- **Fetta 4 — Test T68t, T68u, T68v**, scritti prima del codice: `FATTA`.
- Cosmetiche #964 (test della riga della riflessione, due fonti per le categorie, crash invece di FAIL in T68t): `DEFERITA` — registrate in `reports/stato_progetto.md`.

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |   6 ++++
 gas.py                             |  23 ++++++++++++--
 modules/memory/store.py            |  11 +++++++
 reports/diff_sessione.md           |  28 ++++++++---------
 reports/handoff.md                 | n/d
 reports/roadmap.md                 |   2 +-
 reports/stato_progetto.md          |   5 ++-
 reports/ultimo_report.md           |  65 ++++++++-------------------------------
 tests/test_unit_kernel.py          |  48 +++++++++++++++++++++++++++++
```

NB: regola «n/d»: il conteggio di `reports/handoff.md` non si può misurare mentre il file si sta scrivendo, quindi la sua riga dice `n/d` e la riga del totale è tolta. Base: `f9650465bfb8d6baa36bab6a35836df02d4f2741`.

## §3 GIT LOG --ONELINE (sessione)

```
01899a92 chore(revisore): memoria review #969 — APPROVATO
433d46a0 Merge origin/main f9650465 (#470) in claude/lezioni-separatori (PR #472); PR aperte nello stato allineate a GitHub
1edb9486 docs(fine-task): #472 riallineata a main 8a107ed3 (#473 #474), review #968
4a15c61c chore(revisore): memoria review #968 — APPROVATO
19c1fcdc Merge origin/main 8a107ed3 (#473 #474) in claude/lezioni-separatori (PR #472)
26084e2e docs(fine-task): #472, riserve della verifica esterna tracciate
bef86f04 docs(fine-task): report e handoff della PR #472 (lezioni, separatori Unicode)
5a0bdc66 fix(lezioni): caratteri invisibili e a-capo Unicode rifiutati nelle lezioni (roadmap §5.4)
00507b3d chore(revisore): memoria review #964 — APPROVATO
b419352b chore(revisore): memoria review #963 — APPROVATO CON RISERVE
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

Commit nel perimetro: `5a0bdc66` (gas.py, modules/memory/store.py, tests/test_unit_kernel.py) e i merge `19c1fcdc` (porta da main il codice della #474) e `433d46a0` (porta il codice della #470). Due verdetti sullo stesso lavoro, incollati integrali: #963-LEZ sul primo diff (sha256 4afa19ac), #964-LEZ sul diff committato (sha256 641229f9).

### Review #969-merge (merge `433d46a0`, main f9650465)

## VERDETTO: APPROVATO

Review #969-merge: merge in corso di origin/main f9650465 (#470) dentro claude/lezioni-separatori.
- PR #472, HEAD 1edb9486, base 8a107ed3.
- Lo sha256 del diff staged è a19bd095, uguale all'inizio e alla fine della review.
- Letture obbligatorie: CLAUDE.md in contesto; stato e memoria letti nell'indice.

**Elementi esaminati**
- `modules/backup/cifrato.py:32` e `tests/test_unit_backup_cifrato.py:1` — arrivati solo da main (#470), insieme a `reports/setup_backup_cifrato.md`. Rischio: un incrocio con il codice del ramo. Esito: **ok**.
  - Tutti e tre identici a f9650465.
  - cifrato.py non importa né gas.py né store.py, quindi non si incrocia con la fetta delle lezioni.
- `gas.py:109`, `modules/memory/store.py:78`, `tests/test_unit_kernel.py:4513` e `reports/roadmap.md` — i file del solo ramo. Esito: **ok**. Identici a HEAD.
- I report di sessione sono quelli di HEAD (regola 3). 0 voci non risolte e 0 marcatori.
- `.claude/agents/memoria_revisore.md:1` — memoria. Esito: **ok**.
  - Rispetto a main: +5/−0 (#963-LEZ e #964-LEZ con le lezioni, #968-merge).
  - I 3 caratteri U+2028 sono invariati.
- `reports/stato_progetto.md:52` — le «PR aperte». Esito: **ok**.
  - Ora elencano #468, #469, #471, #472 e #413: coincidono esattamente con le PR aperte su GitHub, controllate via REST (413, 468, 469, 471, 472).
  - La #470 è tolta dalle aperte e citata tra le mergiate.
  - La cosmetica che avevo segnato nella #968 è chiusa.

**Rischi esplicitamente esclusi (non verificati)**
- Le suite (backup, poi kernel) non le ho rilanciate: il codice dei due lati è identico a quello già revisionato e i due lati non si toccano.
- Va salvato in git solo con tutto verde.

Memoria: riga #969-merge aggiunta al working tree di `/home/user/Gas/.claude/agents/memoria_revisore.md` (+1/−0). NON è in staging e NON è salvata in git (merge in corso): va salvata dopo la chiusura del merge. L'indice sotto review non è stato toccato.

### Review #968-merge (merge `19c1fcdc`, main 8a107ed3)

## VERDETTO: APPROVATO

Review #968-merge: merge in corso di origin/main 8a107ed3 (#473, #474) dentro claude/lezioni-separatori.
- PR #472, HEAD 26084e2e, base 6486c86c.
- Lo sha256 del diff staged è 80daa0cc, uguale all'inizio e alla fine della review.
- Letture obbligatorie: CLAUDE.md in contesto; stato e memoria letti nell'indice.

**Elementi esaminati**
- `gas.py:109`, `modules/memory/store.py:78` e `tests/test_unit_kernel.py:4513` — i file del solo ramo, cioè il codice delle review #963 e #964. Esito: **ok**. Identici a HEAD.
- `modules/telegram/bot.py:105` e `tests/test_unit_telegram_voce.py:649` — dei 6 file arrivati solo da main (codice della #474 e test, test e dati del bot, `.github/workflows/verifica-bot.yml`), questi due sono il codice e il test della #474. Esito: **ok**. Tutti e 6 identici a 8a107ed3.
- `reports/roadmap.md`: `git merge-file` a tre vie è pulito e uguale all'indice. I report di sessione sono quelli di HEAD (regola 3). 0 voci non risolte e 0 marcatori.
- `.claude/agents/memoria_revisore.md:1` — memoria. Esito: **ok**.
  - Rispetto a main: +4/−0, cioè #963-LEZ e #964-LEZ con le loro lezioni.
  - I 3 caratteri U+2028 sono invariati.
- `reports/stato_progetto.md:54` — stato. Esito: **ok con cosmetica**.
  - Rispetto a main cambia una sola riga: #474 tolta, #472 tenuta.
  - Problema ereditato da main: tra le «PR aperte» restano #466 (riga 54) e #473 (riga 57), già mergiate, e manca #471. Su GitHub (REST) sono aperte 413 e 468–472.

**Rischi esplicitamente esclusi (non verificati)**
- Le suite (voce + notte, poi kernel) non le ho rilanciate. Il codice dei due lati è identico a quello già provato nelle review #964 e #967 e non si incrocia: la #474 tocca bot.py, il ramo tocca gas.py e store.py.
- Va salvato in git solo con tutto verde.

Memoria: riga #968-merge aggiunta al working tree di `/home/user/Gas/.claude/agents/memoria_revisore.md` (+1/−0). NON è in staging e NON è salvata in git (merge in corso): va salvata dopo la chiusura del merge. L'indice sotto review non è stato toccato.

### Review #963-LEZ

## VERDETTO: APPROVATO CON RISERVE

Review #963-LEZ: roadmap §5.4, «separatori Unicode insoliti non rifiutati nelle lezioni».
- Diff staged su claude/lezioni-separatori sopra 6486c86c: 3 file, +56/−1. Lo sha256 è 4afa19ac (4afa19ac3adf8a6ac30b9b3becac5060917e678f944238b34ede239bc3793c02), uguale all'inizio e alla fine della review.
- Letture obbligatorie: CLAUDE.md in contesto; stato_progetto (righe di R9 e delle lezioni), roadmap riga 368, coda della memoria.
- Harness ridotto coi blocchi T68t/T68u presi dall'indice: 5/5 PASS. Mutanti: 8 uccisi su 9.

**Elementi esaminati**
- `modules/memory/store.py:78` e `modules/memory/store.py:1682` — rifiuto in scrittura delle categorie Zl, Zp, Cc, Cf e Cs. Rischio: un percorso di scrittura che lo aggira. Esito: **ok**.
  - `aggiungi_lezione` è l'unico punto che fa INSERT nelle lezioni. La chiamano la riflessione (`gas.py:5323`) e la CLI (`gas.py:7842`). L'UPDATE cambia solo lo stato.
  - `unicodedata` è già importato in store.py e in gas.py.
  - I mutanti «rifiuto tolto», «senza Cf», «senza Zl», «senza Zp» e «senza Cc» vengono uccisi da `tests/test_unit_kernel.py:4513`.
- `gas.py:109` e `gas.py:4965` — `_lezione_una_riga` nel pin, prima di `_sanitize_memory_text`. Rischio: una lezione vecchia che crea righe finte nel prompt. Esito: **ok**.
  - Uccisi da `tests/test_unit_kernel.py:4529` i mutanti «una_riga non chiamata», «una_riga senza Cf» e «split solo sullo spazio».
  - `str.split()` copre tutti i separatori su cui spezza `splitlines` (U+2028, U+2029, NEL, VT, FF, FS/GS/RS).
  - Il fallimento resta fail-safe: il try esistente restituisce ("", "").
- `tests/test_unit_kernel.py:4514` — i casi di T68t. Esito: **riserva R-963LEZ-1**.

**Riserve**
- **R-963LEZ-1 BASSA (test)**: il mutante «senza Cs» sopravvive, e non è equivalente.
  - Sonda con un surrogato solitario («abc\ud800def»): col codice viene rifiutato pulito con il codice U+D800. Col mutante esce una `UnicodeEncodeError` dall'INSERT, fuori da `aggiungi_lezione`.
  - Un surrogato può arrivare dal modello: in JSON `"\ud800"` diventa un surrogato solitario.
  - Correzione: aggiungere `"\ud800"` ai casi di `_cattivi68t`.
- **COSMETICHE**:
  - La riflessione (`gas.py:5187`) unisce già gli spazi, ma non toglie i Cf delle lezioni vecchie. Si può usare `_lezione_una_riga` anche lì.
  - `gas lezioni` stampa le lezioni vecchie così come sono: un RLO già nel DB può ancora ingannare l'operatore che approva. Vale solo per le righe scritte prima di questa fetta.
  - Le emoji composte con ZWJ (U+200D, categoria Cf) vengono rifiutate; uso privato (Co) e spazio non separabile vengono accettati. Il limite che hai dichiarato cita solo U+FE0F.

**Rischi esplicitamente esclusi (non verificati)**
- La suite completa del kernel (1358/0) e i test della notte (279) sono dati tuoi: non li ho rilanciati. Ho eseguito solo T68t/T68u nell'harness ridotto.
- Il database delle lezioni sul Mac non l'ho visto: se ci sono già lezioni con caratteri invisibili, la pulizia in lettura le copre nel pin ma non nella CLI.

Memoria: riga #963-LEZ e 1 lezione aggiunte a `/home/user/Gas/.claude/agents/memoria_revisore.md` e salvate in git da sole (b419352b). L'indice sotto review non è stato toccato.

### Review #964-LEZ

## VERDETTO: APPROVATO

Review #964-LEZ: secondo giro della §5.4.
- Diff staged su claude/lezioni-separatori sopra b419352b: 3 file, +79/−3. Lo sha256 è 641229f9 (641229f93a01fcf3b9ea64d798fe56a9ca2d79193c85014b93ecd93e510a1a70), uguale all'inizio e alla fine della review.
- Letture obbligatorie: CLAUDE.md in contesto; stato e memoria letti per la #963.
- Harness ridotto coi blocchi da T68t a T68v presi dall'indice: 6/6 PASS. Mutanti: 11 uccisi su 12.

**Elementi esaminati**
- `tests/test_unit_kernel.py:4517` — surrogato aggiunto ai casi di T68t. Rischio: R-963LEZ-1. Esito: **ok, chiusa**.
  - Con «senza Cs» o «rifiuto tolto», T68t ora cade con `UnicodeEncodeError` ('\ud800'). È un'uccisione per crash dello script, non per FAIL, ma la suite diventa comunque rossa.
- `gas.py:118` e `gas.py:7881` — `_lezione_visibile` in `gas lezioni lista`. Rischio: un RLO in una lezione vecchia che inganna chi approva. Esito: **ok**.
  - T68v uccide «visibile non chiamata», «senza Cf» e «senza Zl».
  - Effetto in più: un surrogato vecchio nel DB non fa più fallire il `print`.
- `gas.py:5195` — la riflessione passa ora da `_lezione_una_riga`. Esito: **ok nel codice**, ma il mutante «riflessione col solo split» sopravvive: nessun test copre quella riga (cosmetica).
- Le difese del giro #963 (`modules/memory/store.py:78`, `modules/memory/store.py:1682`, `gas.py:109`, `gas.py:4973`) sono invariate e i loro mutanti restano uccisi.
- Le lezioni proposte stampate da `_stampa_riflessione` sono solo quelle accettate, quindi già filtrate dal rifiuto in scrittura.

**Cosmetiche**
- Nessun test sulla riga della riflessione (`gas.py:5195`).
- Le categorie di `_lezione_visibile` sono scritte a mano invece di riusare `_CATEGORIE_VIETATE_LEZIONE` di store.py: due fonti da tenere allineate.
- Un caso che solleva un'eccezione in T68t ferma la suite intera invece di dare un FAIL leggibile.
- Il limite su ZWJ, Co e NBSP va dichiarato nello stato, come hai scritto.

**Rischi esplicitamente esclusi (non verificati)**
- La suite completa del kernel (1359/0) è un dato tuo: non l'ho rilanciata. Ho eseguito solo da T68t a T68v nell'harness ridotto.
- La resa di «⟨U+XXXX⟩» nel terminale del Mac non l'ho provata.

Memoria: riga #964-LEZ e 1 lezione (un harness che conta solo le righe [FAIL] scambia un crash per un mutante vivo) aggiunte a `/home/user/Gas/.claude/agents/memoria_revisore.md` e salvate in git da sole (00507b3d). L'indice sotto review non è stato toccato.

## §5 DELTA TEST DEL MOTORE

`tests/test_unit_kernel.py`: T68t, T68u e T68v nuovi. Prima del codice erano rossi (4 FAIL). Riepilogo reale sul diff committato:

```
=== RIEPILOGO: 1359 PASS, 0 FAIL ===
exit=0
```

`tests/test_unit_notte.py`: 279 passed (usa `aggiungi_lezione`).

Sul merge con main f9650465: kernel `=== RIEPILOGO: 1359 PASS, 0 FAIL ===` (exit=0); `tests/test_unit_backup_cifrato.py` 65 passed. Sul merge con main 8a107ed3: kernel `=== RIEPILOGO: 1359 PASS, 0 FAIL ===` (exit=0); `tests/test_unit_telegram_voce.py` più `tests/test_unit_notte.py`: 359 passed.

## §6 STATO CI

Run del ramo al momento della scrittura (`gh api …/actions/runs?branch=claude/lezioni-separatori`):

```
49298869500	verifica-bot	completed/success	1edb9486
49298863020	CI	completed/success	1edb9486
48857880657	verifica-bot	completed/success	26084e2e
```

Mappatura commit → run:
- `1edb9486` (fine-task del primo riallineamento): CI 49298863020 e verifica-bot 49298869500, success.
- `26084e2e`: verifica-bot 48857880657 success; la sua CI non è fra le ultime 3 run elencate.
- i commit precedenti: run nell'handoff a `1edb9486`.
- il merge `433d46a0` e la memoria `01899a92`: nessuna run su questo SHA, perché si pushano insieme al commit di fine-task.
- commit di fine-task (questo file): run non ancora disponibile alla scrittura dell'handoff.

## §7 RISERVE APERTE

- R-963LEZ-1 BASSA (surrogato senza test): chiusa nel diff committato.
- Cosmetiche #964-LEZ, registrate nello stato: nessun test sulla riga della riflessione (`gas.py:5195`); categorie di `_lezione_visibile` scritte a mano invece di riusare `_CATEGORIE_VIETATE_LEZIONE`; un caso di T68t che solleva ferma la suite invece di dare un FAIL.
- Verifica esterna su bef86f04 (https://github.com/Gasss23/Gas/pull/472#issuecomment-7632040011): APPROVATO CON RISERVE. V-1 BASSA: `_stampa_riflessione` stampa `lz['testo']` senza `_lezione_visibile`, e il controllo dei doppioni `esistenti` della riflessione usa solo `split()` (una lezione vecchia con caratteri di formato non combacia col suo doppione); effetto trascurabile perché i testi nuovi sono filtrati in scrittura. V-2 COSMETICA = cosmetiche #964 qui sopra. Kernel da loro 1358/1: T31g, dipende dall'ambiente (fastembed assente), lo stesso sulla base. Tracciate in `reports/stato_progetto.md`.
- Limiti dichiarati: emoji composte con ZWJ rifiutate; uso privato (Co) e spazio non separabile accettati. Resa di ⟨U+XXXX⟩ nel terminale del Mac non provata.

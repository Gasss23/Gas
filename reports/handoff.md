# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-17 — Firme a voce: riserve basse della #489 (mittente, ripiego, filtro del testo) e riga R8 di ElevenLabs

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #495 (https://github.com/Gasss23/Gas/pull/495). Regola di M1 (PR #492): con bot success, CI verde e sole riserve basse o cosmetiche la mergia M1.
2. (non urgente, invariate) Altre azioni nella lista bianca delle firme a voce; firma a voce dal microfono del Mac.

---

## §1 SCOPE & ESITO FETTE

- **Fetta 1 — Secondo passaggio di M1 sulla #489** (altro membro non chiude la firma; domanda «sì» lasciata a `conferma_annullo` senza firma né richieste): `FATTA`
- **Fetta 2 — Bot #489 V-1 su d87f285c** (ripiego dopo `resolve_approval`): `FATTA`
- **Fetta 3 — Verifica esterna #489 V-1/V-2** (domini, email, omoglifi), con R-998-1, R-998-2, R-999-1: `FATTA`
- **Fetta 4 — Bot #487 V-1** (riga R8 di ElevenLabs): `FATTA`
- **Fetta 5 — R-995-2** (segno «a voce» nel registro): `DEFERITA — limite dichiarato, fetta a parte`

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |  5 +++++
 modules/telegram/bot.py            | 83 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++---------------------
 reports/design_cancello.md         | 26 +++++++++++++++-----------
 reports/diff_sessione.md           | 27 +++++++++++++++++----------
 reports/handoff.md                 | n/d
 reports/roadmap.md                 |  4 ++--
 reports/stato_progetto.md          |  5 ++---
 reports/ultimo_report.md           | 35 +++++++++++++++++------------------
 tests/test_unit_telegram_voce.py   | 84 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++---
```

NB: la riga di `reports/handoff.md` porta `n/d` (il suo conteggio non è misurabile mentre si scrive) e la riga di totale è tolta (regola «n/d», decisione dell'operatore del 2026-10-24).

## §3 GIT LOG --ONELINE (sessione)

```
cf85bf1d fix(voce): riserve basse delle firme a voce (#489): firma chiusa solo dal suo mittente, esito di ripiego, filtro di domini e alfabeto
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

Commit cf85bf1d (`modules/telegram/bot.py`, `tests/test_unit_telegram_voce.py`). Tre verdetti integrali sullo stesso commit, in ordine: #998-VOCE sul primo diff, #999-VOCE dopo R-998-1/R-998-2, #1000-VOCE dopo R-999-1.

Review #998-VOCE:

## VERDETTO: APPROVATO CON RISERVE

Review #998-VOCE. Ho fatto le letture obbligatorie: CLAUDE.md (sez. 5, 8 e 10), le voci #489/voce-firme-basse di reports/stato_progetto.md e la memoria.

**Cosa ho esaminato**: il diff staged su `claude/voce-firme-basse` sopra 57bb9871. Sono 5 file, +132/−37, sha256 ece0f361; worktree e indice sono identici. `tests/test_unit_telegram_voce.py`: 135 passed. Ho eseguito 14 mutanti sul codice mutato, poi ho ripristinato il file e ricontrollato che sia identico all'originale.

**Elementi del diff esaminati**
- `modules/telegram/bot.py:1251` — `prendi_di` toglie la firma solo se `voce[2] == mittente`; con un mittente diverso restituisce (None, True). Rischio: un altro membro blocca o forza una firma. Esito: ok.
  - Forzare non può: il controllo `mittente != chi` resta. Bloccare non può più.
  - Mutante «ignora il mittente»: ucciso.
  - Un messaggio senza `from` (admin anonimo) non chiude la firma: va bene.
  - Un forward dell'operatore ha lo stesso from.id, quindi chiude la firma e risponde `_COMANDO_SOLO_TUO`. È accettabile: chiudere va nel verso sicuro ed è coerente con «ogni altro messaggio tuo la chiude».
- `modules/telegram/bot.py:1035` e `modules/telegram/bot.py:1048` — `togli_di` nei rami «non testo» e «vocale non capito». Rischio: rami senza test. Esito: riserva R-998-1, BASSA.
  - I mutanti M3 e M4 (tornare a `togli` in questi due rami) restano VIVI: nessun test manda una foto o un vocale non trascritto da un altro membro.
  - Il ramo testo (`modules/telegram/bot.py:1058`) invece è coperto: mutante ucciso dal test a `tests/test_unit_telegram_voce.py:935`.
- `modules/telegram/bot.py:1400` — ritorno False prima di togliere CONFERME quando non c'è firma né richieste. Rischio: la domanda «sì» persa o consumata due volte. Esito: ok.
  - Il mutante «senza ritorno» è ucciso dalla spia su `conferma_annullo` (`tests/test_unit_telegram_voce.py:1150`).
  - Il mutante «senza `not di_altri`» è vivo ma quasi equivalente: con una firma aperta c'è anche una richiesta in coda.
  - Un altro membro che dice «Procedi» fa ancora cadere la domanda «sì» dell'operatore (`modules/telegram/bot.py:1413` passa comunque da `CONFERME.togli`). Non è un difetto nuovo: è la regola già esistente di `_gestisci_parlato`, secondo cui un messaggio non fidato fa cadere la domanda.
- `modules/telegram/bot.py:1446` — try/except dopo `resolve_approval`. Rischio: il turno del modello dopo una firma già registrata. Esito: ok.
  - Mutante ucciso dal test a `tests/test_unit_telegram_voce.py:1134`.
  - COSMETICA: se `risolta` è False e `componi_esito_firma` solleva, il ripiego dice «Firma a voce registrata», ed è falso. È teorico, perché in quel caso la funzione è una sola f-string.
- `modules/telegram/bot.py:1226` e `modules/telegram/bot.py:1297` — filtro di domini, email e alfabeto. Rischio: la verifica esterna #489 V-1/V-2 chiusa solo in parte. Esito: riserva R-998-2, BASSA.
  - Le mie sonde passano, cioè il testo risulta rileggibile a voce:
    - `«vai su caffè.it/offerta»` e `«sito perché.com»`: la classe prima del punto è ASCII, quindi gli IDN passano.
    - omoglifi con «LATIN» nel nome: `«Rossı»` (i senza punto), `«ɑvvisa»`, `«ꞵ»`, `«Ｒossi»` (a tutta larghezza), la combinante U+0363.
  - Lo stato e il design §4g dicono «chiuse» e tolgono il limite dichiarato: è sovrastimato.
  - Rimedio suggerito: classe Unicode prima del punto (es. `[^\W_]\.[^\W\d_]{2,}`); per l'alfabeto, limite a U+0000–U+017F più `_SEGNI_AMMESSI`, oppure NFKC uguale al testo. In alternativa si dichiara il limite.
  - Impatto basso: l'avviso va solo all'operatore e lo scritto arriva prima della voce.
  - Mutante «senza @»: vivo, perché l'email del test cade già nel ramo dominio. Va aggiunto un caso tipo `«scrivi a @rossi»`.
  - L'italiano comune resta rileggibile: accenti, ’ “ ” « », €, «10.30», «S.p.A.», «20%». Falsi positivi prudenti, che vanno solo ai bottoni: «v.le Roma», «c.so Italia», «Dott.ssa», «fatto.Domani».
- `modules/telegram/bot.py:1216` e `modules/telegram/bot.py:1365` — COSMETICA: il commento di sezione e il testo dell'offerta all'operatore dicono ancora «qualunque altro messaggio (della chat) chiude la firma». Ora vale solo per i messaggi dello stesso mittente.
- `tests/test_unit_telegram_voce.py:1168` — COSMETICA: `mp.undo()` non sta in un finally; se `_dici` solleva, la spia resta. Va bene usare la fixture `monkeypatch`, e l'`import pytest as _pt` (riga 1164) è superfluo.

**Wall of Shame**: nessuno slicing della history e nessuna simulazione di output dei tool nel codice; i finti `KernelFirma` sono doppi di test. Il §9 è rispettato: ogni ramo nuovo resta dentro il try esterno con log.

**Rischio escluso**: non ho verificato la suite del kernel, che è in corso dal chiamante (sul diff #489 era 1387/0). Il diff tocca solo `bot.py` e il test della voce, ma l'esito va riportato nell'handoff. Non ho provato nemmeno la resa di ElevenLabs/Groq sugli omoglifi ammessi, perché in dev non c'è la rete verso i provider.

**Riserve da tracciare in stato_progetto.md**
- R-998-1 BASSA: test per altro mittente nei rami non-testo e vocale-non-capito (M3/M4).
- R-998-2 BASSA: IDN e omoglifi latini passano il filtro; correggere oppure dichiarare il limite in design §4g e nello stato (oggi entrambi dicono «chiuse»).
- COSMETICHE: testo del ripiego quando `risolta` è False; commento e testo dell'offerta (`modules/telegram/bot.py:1216`, `modules/telegram/bot.py:1365`); `mp.undo` non in un finally.

**Memoria**: ho aggiunto in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md` la riga `#998-VOCE` (#998 è libero su main, che arriva a #997) e una lezione sui filtri di alfabeto basati su «LATIN» nel nome Unicode e sugli IDN. La riga NON è salvata: l'hook del gate di review blocca i comandi che contengono «commit» finché il marcatore non corrisponde al diff staged. Va nel salvataggio di fine-task, come per #994-#997.

Review #999-VOCE:

## VERDETTO: APPROVATO CON RISERVE

Review #999-VOCE, sul delta rispetto alla #998. Diff staged su `claude/voce-firme-basse` sopra 57bb9871: 5 file, +162/−40, sha256 cadd632b; worktree e indice sono uguali. `tests/test_unit_telegram_voce.py`: 146 passed. Ho eseguito 10 mutanti sul codice mutato, poi ho ripristinato il file e ricontrollato che coincide con l'indice.

**Elementi del diff esaminati**
- `modules/telegram/bot.py:1228` — la regex `_INDIRIZZO_RE` usa ora `[^\W_]\.[^\W\d_]{2,}`. Rischio: domini con l'accento (IDN) e falsi positivi sull'italiano. **Esito: ok.**
  - Rifiutati, come deve: `caffè.it/offerta`, `perché.com`, `π.it`, `Rossi.ΑΒ`, `x_y.it`, `Ok.Ciao`.
  - Restano rileggibili: `S.p.A.`, `10.30`, `pag.12`.
  - Mutanti: «classe ASCII prima del punto» ucciso (2 test falliti), «senza @» ucciso. Vivo solo «TLD ASCII», quasi equivalente: un'estensione accentata dopo un carattere ASCII non è un dominio vero.
- `modules/telegram/bot.py:1302` — l'alfabeto ammette solo ASCII, il range 0xC0–0xFF e `_SEGNI_AMMESSI`. Rischio: omoglifi latini. **Esito: ok.**
  - Rifiutati: `Rossı`, `ɑvvisa`, `Ｒossi` (a tutta larghezza), la combinante U+0363.
  - Restano ok: accenti, ’ “ ” « », €, °, ×.
  - Mutanti uccisi: range esteso fino a 0x17F, range tolto, segni vuoti.
- `modules/telegram/bot.py:1301` insieme a `modules/telegram/bot.py:1229` — il controllo `NFKC(testo) == testo`. **Esito: riserva R-999-1, BASSA.**
  - È ridondante col range: il mutante «senza NFKC» sopravvive, 146/0.
  - Il suo unico effetto è rifiutare «…» (U+2026), perché NFKC lo trasforma in «...». Ma «…» sta proprio in `_SEGNI_AMMESSI`: quella voce della lista è morta.
  - Ne nasce una regressione nel verso prudente: «Aspetta… arrivo» ora va ai bottoni, prima del delta no.
  - Rimedio, una delle due:
    - togliere il controllo NFKC: il range lo copre già;
    - oppure normalizzare escludendo i segni ammessi, e aggiungere un caso con «…» al test dell'italiano normale.
- `modules/telegram/bot.py:1035` e `modules/telegram/bot.py:1048` — R-998-1. **Esito: ok, chiusa.** I mutanti `togli_di` → `togli` nel ramo «niente testo» e nel ramo «vocale non capito» ora sono uccisi (2 su 2), dal test parametrizzato nuovo di `tests/test_unit_telegram_voce.py`.
- `modules/telegram/bot.py:1454` — il ripiego scrive «NON registrata» quando la firma non è risolta. **Esito: ok.** Il mutante «sempre registrata» è vivo ma il caso è teorico: con `risolta` False, `componi_esito_firma` è una sola f-string. Cosmetica, nessuna azione richiesta.
- Le cosmetiche sono chiuse: il commento a `modules/telegram/bot.py:1216` e il testo dell'offerta a `modules/telegram/bot.py:1371` dicono ora «qualunque altro tuo messaggio»; la spia del test usa la fixture `monkeypatch`.

**Wall of Shame**: nessuno slicing della history e nessuna simulazione di output dei tool. Il §9 è invariato: tutto resta dentro i try con log.

**Rischio escluso**: non ho verificato la suite del kernel, che è in corso dal chiamante (sul diff #489 era 1387/0). Va riportata nell'handoff. Non ho provato nemmeno la resa reale di ElevenLabs e Groq sui testi ammessi, perché in dev non c'è la rete verso i provider.

**Da tracciare in `reports/stato_progetto.md`**
- R-999-1 BASSA: «…» rifiutato da NFKC nonostante sia nella lista dei segni ammessi.
- Va corretta anche la voce dello stato (riga 100), che dà R-998-2 come chiusa senza residui.
- Il design (`reports/design_cancello.md:323`) dice «segni comuni»: oggi «…» non passa, quindi o si corregge il codice o si corregge il testo.

**Memoria**: in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md`, sotto la `#998-VOCE` ancora non salvata, ho aggiunto la riga `#999-VOCE` e una lezione sulla normalizzazione NFKC che toglie dalla lista una voce come «…». Anche questa riga NON è salvata: va nel salvataggio di fine-task, perché l'hook del gate blocca i comandi di commit finché il marcatore non corrisponde al diff staged.

Review #1000-VOCE:

## VERDETTO: APPROVATO

Review #1000-VOCE sul delta che chiude R-999-1: la riserva BASSA per cui «…» era rifiutato. Diff staged su `claude/voce-firme-basse` sopra 57bb9871: 5 file, +162/−40, sha256 1626e302. Worktree e indice sono uguali. `tests/test_unit_telegram_voce.py`: 147 passed.

**Elementi del diff esaminati**
- `modules/telegram/bot.py:1301` — il controllo NFKC è stato tolto; al suo posto c'è un commento con R-999-1. Rischio esaminato: togliendolo si riaprono gli omoglifi o le lettere a tutta larghezza? Esito: **ok**. Il controllo sull'alfabeto alla riga successiva li ferma ancora tutti. Prova eseguita: Ｒossi, Rossı, la combinante U+0363, «e» con accento separato (U+0301) e caffè.it vengono ancora rifiutati, mentre «Aspetta… arrivo» ora passa.
- `modules/telegram/bot.py:1302` insieme a `modules/telegram/bot.py:1229` — il controllo sull'alfabeto (ASCII, lettere accentate 0xC0–0xFF, segni ammessi) è invariato. Rischio esaminato: un test che tenga davvero «…» nella lista. Esito: **ok**. Il mutante che toglie «…» dai segni ammessi viene ucciso da `tests/test_unit_telegram_voce.py:1184`.
- `tests/test_unit_telegram_voce.py:1184` — nuovo caso «Aspetta… arrivo» tra i testi italiani che restano rileggibili. Rischio esaminato: è un test che non distingue il codice vecchio dal nuovo? Esito: **ok**. Il mutante che rimette il controllo NFKC viene ucciso: 1 test fallito, 146 passati.
- `reports/stato_progetto.md`: R-999-1 risulta chiusa e il motivo scritto («ridondante col range dei caratteri») è giusto.

Mutanti eseguiti sul codice mutato: 2 su 2 uccisi. Dopo ho ripristinato il file e ricontrollato che corrisponde all'indice.

**Wall of Shame**: nessuno slicing della history e nessuna simulazione di output dei tool. Il §9 è invariato: tutto resta dentro il try con log.

**Rischio escluso**: non ho verificato la suite del kernel, che è in corso dal chiamante (sul diff #489 era 1387 PASS e 0 FAIL); va riportata nell'handoff. Non ho provato nemmeno la resa reale di ElevenLabs e Groq su «…», perché in dev non c'è rete verso i provider.

**Riserve**: nessuna nuova. Restano solo le cosmetiche già note dalla #999: il mutante «estensione del dominio solo ASCII», che è quasi equivalente, e la frase «NON registrata» senza test, caso teorico.

**Memoria**: ho aggiunto la riga `#1000-VOCE` in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md`, sotto le #998 e #999. Nessuna lezione nuova. Le tre righe NON sono ancora committate: l'hook del gate blocca i comandi di commit finché il marcatore non corrisponde al diff staged. Vanno nel salvataggio di fine-task.

## §5 DELTA TEST DEL MOTORE

- `tests/test_unit_kernel.py`: 1396 PASS, 0 FAIL, eseguita sul primo diff della fetta (quello della #998; i delta successivi toccano solo `testo_avviso_dicibile`, i commenti e i test della voce). Righe reali:

```
[PASS] T78p update gestiti uno alla volta: nessun gestore passato a thread, pool solo nell'invio e nella voce (che non tocca update, firme né turni)
[PASS] T127a round-trip: a finestra contaminata l'avviso va alla firma e il bot lo rilegge per la firma a voce
[PASS] T127b «Procedi» a voce: firmata dall'operatore ammesso, eseguita una volta con gli argomenti salvati, esito nella storia
[PASS] T127c write_file alla firma: solo bottoni, «Procedi» a voce non firma
=== RIEPILOGO: 1396 PASS, 0 FAIL ===
```

- `tests/test_unit_telegram_voce.py`: 147 passed sul diff finale (prima della fetta 126).
- Nessun FAIL fuori scope.

## §6 STATO CI

Run sul branch al momento della scrittura (`gh api repos/Gasss23/Gas/actions/runs?branch=claude/voce-firme-basse`):

```
50176583422 verifica-bot cf85bf1d completed skipped
50176575507 CI cf85bf1d in_progress null
```

- cf85bf1d: run elencate sopra (pushato da solo, prima del fine-task).
- Commit di fine-task: run non ancora disponibile alla scrittura dell'handoff.

## §7 RISERVE APERTE

- R-995-2 BASSA (dalla #489): la firma a voce è registrata nella coda come quella dei bottoni; la distingue solo `gas_debug.log`. Limite dichiarato.
- COSMETICHE #999/#1000: mutante «estensione del dominio solo ASCII» quasi equivalente; frase «NON registrata» del ripiego senza test (caso teorico).
- COSMETICA #995/#996 (dalla #489): due controlli in più all'offerta e al «Procedi» senza test (mutanti vivi).

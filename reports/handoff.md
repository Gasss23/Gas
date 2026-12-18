# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-18 — buongiorno a voce (richiesta di M1; sotto-chat di M1)

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #520 (https://github.com/Gasss23/Gas/pull/520) secondo CLAUDE.md §10 (numero e URL dalla risposta di `gh api repos/Gasss23/Gas/pulls`, POST del 18-12). La mergia M1. Non tocca `scripts/` né i file della #518/#519.
2. Dopo il merge, sul Mac: `git pull` in `~/Gas` e riavvio del server voce e dell'ascolto (`com.gas.voce.server`, `com.gas.ascolto`). Per spegnere il buongiorno `GAS_VOCE_BUONGIORNO=0` nel `.env`.

---

## §1 SCOPE & ESITO FETTE

- **Fetta 1 — buongiorno a voce alla prima attivazione del giorno (firme in attesa, compiti in sottofondo; solo numeri)**: `FATTA`
- **Fetta 2 — interruttore `GAS_VOCE_BUONGIORNO` e riga in bacheca per la chat voce (richieste di M1)**: `FATTA`
- **Fetta 3 — riserve della review #1046**: `FATTA`
- **R-1047-1/2/3/4**: `DEFERITA — basse e cosmetiche, nello stato (R-1047-1 tocca `do_POST`, che cambia anche la #509)`

---

## §2 GIT DIFF --STAT (sessione)

BASE = 87a7faab (main dopo il merge della #517).

```
 .claude/agents/memoria_revisore.md |   6 ++++++
 .gitignore                         |   1 +
 modules/voice/buongiorno.py        | 138 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
 modules/voice/server.py            |  15 ++++++++++++++-
 reports/bacheca.md                 |   1 +
 reports/diff_sessione.md           |  17 ++++++++++-------
 reports/handoff.md                 | n/d
 reports/stato_progetto.md          |  11 ++++++++---
 reports/ultimo_report.md           |  22 +++++++++-------------
 tests/conftest.py                  |   3 +++
 tests/test_unit_voice_server.py    | 123 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
```

NB: la riga di `reports/handoff.md` porta `n/d` (il suo conteggio non è misurabile mentre si scrive) e la riga di totale è tolta (regola «n/d», decisione dell'operatore del 2026-10-24).

## §3 GIT LOG --ONELINE (sessione)

```
fc7bdb3b voce: buongiorno calcolato una volta per richiesta, coda ferma e compiti a orario
7719b85a chore(revisore): memoria review #1047 — APPROVATO CON RISERVE
afc27745 chore(revisore): memoria review #1047 — APPROVATO CON RISERVE
74620b30 voce: buongiorno a voce alla prima attivazione del giorno
c8c7948a chore(revisore): memoria review #1046 — APPROVATO CON RISERVE
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

Commit 74620b30 (buongiorno a voce): review #1046, verdetto integrale:

## VERDETTO: APPROVATO CON RISERVE

Review #1046. Ho revisionato il diff staged su `claude/voce-buongiorno` sopra 87a7faab: 5 file, +207/−1. Lo sha256 del diff è fee65571…, uguale prima e dopo la review, e il worktree coincide con l'indice. Prima della review ho letto CLAUDE.md §5, §8, §9 e §10, `reports/stato_progetto.md` (solo le parti che servivano) e la memoria del revisore.

**Elementi del diff esaminati**
1. `modules/voice/buongiorno.py:77-101` (frase): compone il saluto solo con frasi fisse e interi. Rischi esaminati: testo del modello o di terzi, tipi strani, eccezioni. Una sonda con valori bool, float e negativi dà "". Il test controlla che "offerte" e "SEGRETA" siano assenti. L'ho provata con la memoria SQLite vera: con 2 approvazioni in attesa dice «Buongiorno. Hai 2 firme in attesa su Telegram.», con la memoria degradata dà "". Esito: **ok**.
2. `modules/voice/buongiorno.py:104-113` (segna_detto): scrittura atomica tramite tmp e `os.replace`, mai eccezioni. Esito: **riserva cosmetica** (R-1046-4).
3. `modules/voice/server.py:1439-1441`: il saluto va davanti ai compiti finiti dentro `_compiti_finiti`. Rischio esaminato: dove e quando viene calcolato. Esito: **riserva** (R-1046-1).
4. `modules/voice/server.py:1453-1456`: il segno si scrive solo in `_segna_finiti_letti`, cioè dopo la consegna, con le stesse regole già in uso per i compiti finiti (con schermo alla prima riga, senza schermo quando il prefisso è stato detto). Esito: **ok**. Mutanti uccisi: «segno sempre» e «segno prima della consegna».
5. `tests/conftest.py:18`: il buongiorno è spento per tutte le suite pytest. Se togli questa riga, i test F32 che si aspettano «Ho finito il compito…» come prima frase falliscono, quindi la riga serve. La suite del kernel gira come script senza conftest, ma importa il server voce solo per controllare dei nomi. Esito: **ok**.
6. `tests/test_unit_voice_server.py:4321` e `tests/test_unit_voice_server.py:4337`: ordine «Buongiorno.» → compiti → compito finito → risposta, poi niente al secondo turno; nessun segno se la sintesi fallisce senza schermo. Esito: **ok**. Mutanti uccisi: saluto dopo i finiti, `gia_detto` ignorato.
7. Contesto: `modules/voice/server.py:1283` e `modules/voice/server.py:1346`. `_compiti_finiti` si chiama due volte: la prima come predicato dell'anticipo, prima del turno; la seconda come prefisso, dopo il turno.
8. `.gitignore:83`: `git check-ignore` conferma che `.gas_voce_buongiorno` è ignorato. Esito: **ok**.

**Vincoli di M1**: nessun file in comune con la #518 o la #519, niente `scripts/`. Con la #509 aperta (`claude/voce-tempi`, 806914f9) non ci sono blocchi modificati in comune: la #509 tocca `do_POST`, l'anticipo e i tempi, mai `_compiti_finiti` né `_segna_finiti_letti`.

**Test** (sull'indice esportato in `/tmp/claude-0/s/503663808920/scratchpad/rev1046_idx/`): suite della voce 1264 passed (server voce 336, le altre 928, come dichiarato), cassetta 227 passed (2 test che usano `git check-ignore` li ho rilanciati nel repo vero). Nessuna history toccata, nessuna simulazione di tool, nessun modello coinvolto.

**Finding**
- **R-1046-1 BASSA**: il saluto si calcola dopo `run_turn` (`modules/voice/server.py:1346`), quindi conta anche le firme e i compiti creati dal turno stesso. Esempio: «manda la mail…» porta a «Buongiorno. Hai 1 firma in attesa su Telegram.», oppure «fai X in sottofondo» porta a «Uno è in corso.». Questo contraddice la docstring («cosa è successo mentre l'operatore era via»). Se prima del turno non c'era niente da dire, l'anticipo parte e il saluto esce in mezzo alla risposta. Una sonda con le firme 0 prima del turno e 1 dopo produce l'audio `['Uno.', 'Buongiorno.', 'Hai 1 firma in attesa su Telegram.', 'Due.']`. Correzione suggerita: calcolare il saluto una volta prima del turno (per esempio memorizzarlo alla prima chiamata della richiesta) e riusarlo.
- **R-1046-2 BASSA**: «In coda: N.» e «Uno è in corso.» non hanno test. I mutanti che le tolgono sopravvivono (5 passed). Stessa ricaduta di R-1032-2 e R-1034-2.
- **R-1046-3 BASSA**: dice «In coda: 2.» anche quando la coda è ferma (`pausa_registro`, verificato con sonda), mentre la notte lo dichiara. Inoltre `a_orario` (`modules/voice/buongiorno.py:89`) non esiste su main: è codice morto e senza test. Con la #518 i compiti a orario verrebbero sommati alla coda, mentre il messaggio della notte li tiene separati («in coda: X · a orario: Y»).
- **R-1046-4 COSMETICA**: il file temporaneo si chiama `..gas_voce_buongiorno.tmp.<pid>` (doppio punto), non è in `.gitignore` (gli altri tmp del repo sì) e resta in `~/Gas` se `write_text` o `replace` falliscono (verificato con sonda).
- **R-1046-5 COSMETICA**: `_buongiorno` non viene azzerato in `do_POST`, contro lo schema R-711-3-M2 (oggi è innocuo: con HTTP/1.0 c'è una sola richiesta per handler). L'import in `_segna_finiti_letti` è fuori dal try (irraggiungibile). Il saluto sta nello stesso try dopo `_finiti_jobs`: un'eccezione lì farebbe segnare come letti compiti mai detti (oggi impossibile, perché `frase` non solleva). Il «24» è scritto a mano invece di usare `RESOCONTO_ORE`.
- **R-1046-6 BASSA da dichiarare**: il «giorno» è la data locale. Un'attivazione alle 00:30, o una falsa attivazione con la stanza vuota, consuma il saluto del mattino (vale lo stesso per i compiti finiti: «consegnato al client» non vuol dire «ascoltato»). Se il segno non si può scrivere, il saluto si ripete a ogni attivazione, con un warning ogni volta.

**Rischi esclusi (non verificati)**
- Comportamento sul Mac reale (client vocale, ElevenLabs vero, fuso orario del Mac, riavvio del server voce dopo il pull): non riproducibile qui.
- Suite del kernel (1438) non rilanciata: il diff non tocca `gas.py` né quello che il kernel importa, salvo il server voce, che il kernel importa solo per controllare dei nomi.
- Merge reale con la #509: ho verificato solo che le parti modificate non si sovrappongono, senza fare il merge.

**Note per te**
- Il server voce cambia comportamento in modo predefinito (acceso). Dopo il merge serve `git pull` in `~/Gas` e il riavvio del server voce. Conviene scrivere `GAS_VOCE_BUONGIORNO=0` tra gli interruttori in `reports/stato_progetto.md`.
- Ho scritto la riga contatore #1046 e 2 lezioni in `/home/user/Gas/.claude/agents/memoria_revisore.md`, committate con `scripts/commit_memoria_revisore.sh` (commit c8c7948a sul ramo). HEAD ora è c8c7948a, ma l'indice staged è intatto (sha256 fee65571… invariato). `reports/bacheca.md` resta modificato e non in staging.

---

Commit fc7bdb3b (riserve #1046): review #1047, verdetto integrale:

## VERDETTO: APPROVATO CON RISERVE

Review #1047 sul diff in staging di `claude/voce-buongiorno`. La base è 74620b30 (il commit della #1046, sopra c8c7948a). Sono 4 file, +83/−11. L'impronta sha256 del diff è 8ba7d255…724e, uguale prima e dopo la review. `reports/bacheca.md` resta fuori dall'indice. I test li ho eseguiti su una copia dell'indice esportata in una cartella a parte, mai in altri worktree.

**Riserve della #1046: 5 chiuse su 6. La R-1046-5 è chiusa solo in parte e il resto diventa R-1047-1.**
- **R-1046-1, chiusa.** L'ho provata col server vero e un kernel finto che crea una firma durante il turno, formato `audio+pezzi`.
  - Sull'indice esce `['Uno.', 'Due.']`: niente saluto e niente segno, quindi il saluto si dirà alla prossima attivazione.
  - Su HEAD lo stesso caso dà ancora `['Uno.', 'Buongiorno.', 'Hai 1 firma…', 'Due.']`.
  - Con una firma già presente prima del turno, il conto resta quello di prima («Hai 1 firma», non 2).
- **R-1046-2, chiusa.** «Uno è in corso.» e «In coda: N.» ora hanno un test, e i due mutanti muoiono.
- **R-1046-3, chiusa.** La frase della pausa e «A orario» detto a parte coincidono col resoconto del ramo della #518, dove `in_pausa = bool(firmati)`, e con la notte.
- **R-1046-4, chiusa.** Con `git check-ignore` il segno e `.gas_voce_buongiorno.tmp.123` risultano ignorati. Il file temporaneo viene tolto quando `os.replace` fallisce.
- **R-1046-6, chiusa.** I limiti sono dichiarati nella docstring.

**Elementi del diff esaminati**
- `modules/voice/server.py:1439`: il saluto si calcola una volta per richiesta. Rischio: saluto a metà di una risposta già partita. Esito: ok, con la sonda sopra; il mutante «cache tolta» muore.
- `modules/voice/server.py:1442`: `_buongiorno = bool(self._saluto)` decide se scrivere il segno. Rischio: se non c'è niente da dire il giorno non deve consumarsi. Esito: riserva R-1047-2.
- `modules/voice/server.py:1054`: `do_POST` azzera gli altri campi della richiesta (righe 1058-1061, commento sul keep-alive) ma non `_saluto`. Esito: riserva R-1047-1.
- `modules/voice/server.py:1455`: la scrittura del segno ora sta in un try col log (§9). Esito: ok.
- `modules/voice/buongiorno.py:104`: in coda e a orario restano separati, non più sommati. Esito: ok, il mutante «somma vecchia» muore.
- `modules/voice/buongiorno.py:115`: frase «La coda è ferma…». Rischio: frase falsa a coda ferma. Esito: ok. Il caso con soli compiti a orario non ha test (R-1047-3).
- `modules/voice/buongiorno.py:126`: in `segna_detto`, file temporaneo con un solo punto, cancellato se la scrittura fallisce; con `root=None` niente eccezione. Esito: ok.
- `modules/voice/buongiorno.py:69`: `_ore()` legge `RESOCONTO_ORE`, con 24 di ripiego. Esito: ok; nota COSMETICA in R-1047-4.
- `tests/test_unit_voice_server.py:4360`, `tests/test_unit_voice_server.py:4376`, `tests/test_unit_voice_server.py:4393`: i tre test nuovi, verdi. Uccidono 9 mutanti su 11.
- `.gitignore:83`: `.gas_voce_buongiorno*`. Esito: ok.
- Contesto, file non toccato: `modules/sottofondo/__init__.py:2154`, dove su main `in_pausa = bool(fila) and _in_pausa(root)`.

**Test e mutanti**
- `test_unit_voice_server` + `test_unit_cassetta`: 564 passati e 2 rossi falsi (`git check-ignore` fuori da un repo git, nella cartella esportata). Nel repo vero quei due passano: in tutto sono i 566 dichiarati.
- Mutanti uccisi: cache tolta, frase della pausa tolta, somma vecchia, unlink tolto, `in_pausa` scambiato con `pausa_registro`, «in corso» tolto, «in coda» tolto, pausa ignorata, ore scritte a mano.
- Mutanti vivi: i due di R-1047-2 e R-1047-3.

**Riserve**
1. **R-1047-1 BASSA, latente.** `_saluto` non viene azzerato in `do_POST` (`modules/voice/server.py:1054`). Ho simulato due chiamate sulla stessa istanza con la consegna in mezzo: il segno risulta scritto (`gia_detto` vero), eppure la seconda richiesta ripete lo stesso saluto. Oggi non succede: `VoiceHandler` non imposta `protocol_version`, quindi resta HTTP/1.0 e ogni richiesta ha la sua istanza. Basta una riga, `self._saluto = None`, insieme agli altri azzeramenti. È il pezzo che restava aperto di R-1046-5.
2. **R-1047-2 BASSA.** Che «niente da dire non consuma il saluto» non ha test. Il mutante `self._buongiorno = True` alla riga 1442 resta vivo, sia sull'indice sia su HEAD. Sonda in `audio+testo+pezzi`: senza niente da dire il segno viene scritto lo stesso, e le firme arrivate dopo quel giorno non si annunciano più. Il caso chiuso da R-1046-1 (firma creata nel turno, annunciata all'attivazione dopo) dipende proprio da questo comportamento.
3. **R-1047-3 COSMETICA.** La pausa con soli compiti a orario non ha test: il mutante `(fila or a_orario)` → `fila` resta vivo. Conta dopo la #518; nel test il resoconto finto ha `in_pausa` falso.
4. **R-1047-4 COSMETICA.**
   - La docstring dice «formati senza voce rapida», ma anche `audio+testo+pezzi` ha la voce rapida: lì manca solo l'invio anticipato. Il caso giusto è «tutti tranne `audio+pezzi`».
   - «/coda» viene detto a voce senza «su Telegram», e «A orario: N.» a orecchio è poco chiaro.
   - `_compiti` non passa `ore=_ore()` a `resoconto`.
   - Manca un test con `git check-ignore` per `.gas_voce_buongiorno*`.
   - Una riga di test è lunga 103 caratteri e `ident` non viene usato.

Antipattern: nessuno slicing della history, nessuna simulazione di tool. Il tetto delle iterazioni e `_get_window` non sono toccati, e il §9 è rispettato.

**Cosa non ho verificato**
- La pronuncia reale di ElevenLabs per «/coda» e «A orario: 2.»: serve la chiave e l'audio del Mac.
- Il comportamento sul Mac con il client H24 vero, incluso un eventuale keep-alive lato client: non si riproduce qui, e oggi il server risponde comunque in HTTP/1.0.
- Le suite `telegram_voce`, `kernel` e `sottofondo`: il diff non tocca codice che usano. Nessun loro test chiama `_compiti_finiti` o il buongiorno (controllato con grep).

**Memoria:** riga #1047 e due lezioni aggiunte in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md`. Committate da sole con lo script della memoria (afc27745, poi 7719b85a per correggere la base nella riga). Il diff in staging non è cambiato.

Sonde usate: `/tmp/claude-0/s/503663808920/scratchpad/sonde/sonda_anticipo.py` e `/tmp/claude-0/s/503663808920/scratchpad/sonde/mutanti.sh`.

## §5 DELTA TEST DEL MOTORE

- `gas.py` non toccato; la suite del kernel non usa il server voce (nessun `VoiceHandler` in `tests/test_unit_kernel.py`).
- `tests/test_unit_voice_server.py`: 8 test nuovi del buongiorno.
- Suite della voce (voice_server, stt, tts, contesto, prova_voci, telegram_voce, voce_ascolto): 1264 passed sul primo commit; voice_server + cassetta 566 passed dopo le correzioni.
- Nessun FAIL.

## §6 STATO CI

- c8c7948a … fc7bdb3b: pushati insieme per aprire la PR; run del push non ancora disponibile alla scrittura dell'handoff; i commit intermedi non avranno una run propria.
- Commit di fine-task che contiene questo file: run non ancora disponibile alla scrittura dell'handoff.
- verifica-bot: parte con l'etichetta `verifica`, messa dopo questo commit.

## §7 RISERVE APERTE

- R-1047-1 BASSA latente: `_saluto` non azzerato in `do_POST` (oggi innocuo: HTTP/1.0, un'istanza per richiesta).
- R-1047-2 BASSA: «niente da dire non consuma il saluto» senza test.
- R-1047-3 COSMETICA: pausa con soli compiti a orario senza test.
- R-1047-4 COSMETICA: docstring sui formati, «/coda» a voce senza «su Telegram», `ore` non passato a `resoconto`, test con `git check-ignore`, riga lunga.
- Limiti dichiarati: data locale (prima attivazione dopo mezzanotte, anche falsa), segno non scrivibile, conti che comprendono quello che il turno ha appena creato nei formati senza invio anticipato.
- Chiuse: R-1046-1/2/3/4/6 (R-1046-5 in parte, il resto è R-1047-1).

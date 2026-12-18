# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-18 — compiti in sottofondo nel messaggio del mattino della notte (richiesta di M1; sotto-chat di M1); ramo riallineato con rebase su main e5734853 dopo il merge della #515

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #516 (https://github.com/Gasss23/Gas/pull/516) secondo CLAUDE.md §10 (numero e URL dalla risposta di `gh api repos/Gasss23/Gas/pulls`, POST del 18-12). Non è una fetta di sicurezza: tocca la notte e una funzione di sola lettura del sottofondo.
2. Dopo il merge, sul Mac: `git pull` in `~/Gas`; nessun riavvio (il giro di notte parte da solo ogni notte).
3. Facoltativa (operatore): titoli dei compiti puliti nel messaggio del mattino, eccezione alla regola della lista bianca del 10-12 (decisione 14 in reports/stato_progetto.md). Oggi solo numeri, confermato da M1.

---

## §1 SCOPE & ESITO FETTE

- **Fetta 1 — sezione «Compiti in sottofondo, ultime 24 ore» nel messaggio Telegram del mattino (riusciti, non riusciti, in corso, in coda, pausa)**: `FATTA`
- **Fetta 2 — riserve della review #1038 (R-1038-1 titoli tolti; R-1038-2 test del ripiego; R-1038-3 niente /ferma; R-1038-4 test ripuliti)**: `FATTA`
- **Titoli dei compiti nel messaggio**: `SALTATA — contro la lista bianca dell'operatore del 10-12 (R-1038-1); M1 ha confermato i soli numeri`
- **Compito «ricorrente»**: `SALTATA — si sovrappone al catalogo della notte (~/.gas_notte.yaml)`
- **R-1039-1/2/3**: `DEFERITA — cosmetiche, tracciate in reports/stato_progetto.md`

---

## §2 GIT DIFF --STAT (sessione)

BASE = e5734853 (main dopo il merge della #515; il ramo partiva da 4dbcacca ed è stato riallineato con rebase).

```
 .claude/agents/memoria_revisore.md |   5 +++++
 modules/notte/notte.py             |  61 ++++++++++++++++++++++++++++++++++++++++++++++-------
 modules/sottofondo/__init__.py     |  37 ++++++++++++++++++++++++++++++++
 reports/bacheca.md                 |   1 +
 reports/diff_sessione.md           |  17 ++++++++-------
 reports/handoff.md                 | n/d
 reports/stato_progetto.md          |  10 ++++++---
 reports/ultimo_report.md           |  34 +++++++++++-------------------
 tests/test_unit_notte.py           | 119 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
```

NB: la riga di `reports/handoff.md` porta `n/d` (il suo conteggio non è misurabile mentre si scrive) e la riga di totale è tolta (regola «n/d», decisione dell'operatore del 2026-10-24).

## §3 GIT LOG --ONELINE (sessione)

```
c546e773 docs(fine-task): handoff della #516 dopo il riallineamento su main e5734853
52cc37fb docs(fine-task): report dei compiti in sottofondo nel messaggio del mattino, PR #516
735753a8 chore(revisore): memoria review #1039 — APPROVATO CON RISERVE
73174688 notte: compiti in sottofondo nel mattino solo coi numeri, mai titoli
15ae0b1d chore(revisore): memoria review #1038 — APPROVATO CON RISERVE
a0449a20 notte: compiti in sottofondo nel messaggio del mattino (prima versione)
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione. Prima del rebase gli stessi commit erano 6043a56d (= a0449a20), 4a70eb88 (= 15ae0b1d), b661e765 (= 73174688), 47a297fb (= 735753a8) e 6ebb1150 (= 52cc37fb, report riscritti al riallineamento): i verdetti qui sotto citano quegli SHA.

## §4 VERDETTO DEL REVISORE (per commit motore)

Nota sul riallineamento: i verdetti sono stati dati prima del rebase su e5734853 (SHA vecchi nel §3). Le righe citate di `modules/notte/notte.py` e `tests/test_unit_notte.py` valgono ancora (la #515 non ha toccato quei file); in `modules/sottofondo/__init__.py` la #515 ha aggiunto codice prima della funzione nuova, che ora sta 115 righe più in basso (`resoconto` alla riga 2100 invece di 1985): le citazioni di quel file vanno lette sul commit di prima del rebase (735753a8 = 47a297fb). Il codice delle due fette non è cambiato col rebase (conflitti solo nei report, nella bacheca e nella memoria del revisore, uniti).

Commit 6043a56d (= a0449a20, prima versione, con i titoli): review #1038. Il verdetto originale citava righe valide a 6043a56d che dopo b661e765 non esistono più (il gate B controlla ogni citazione a HEAD): qui sotto la RIEMISSIONE delle sole citazioni fatta dal revisore (stesso esito, stessi finding, regola F-verdetto-ritoccato); il verdetto originale integrale è nel §8, fuori dal §4 perché le sue citazioni non sono verificabili a HEAD.

## VERDETTO: APPROVATO CON RISERVE

Riemissione delle sole citazioni del verdetto della review #1038 (fine-task §4bis, regola F-verdetto-ritoccato): stesso esito e stessi finding (R-1038-1 MEDIA, R-1038-2 BASSA, R-1038-3 BASSA, R-1038-4 COSMETICA) e stessi elementi esaminati del verdetto originale sul commit 6043a56d. Non è una review nuova: la memoria non è stata toccata.

**Come leggere le citazioni.** Il codice esaminato è quello del commit 6043a56d. La correzione b661e765 (review #1039) ha tolto i titoli e accorciato i file, quindi le righe originali non valgono più. Qui sotto ogni `path:riga` è riferito a HEAD (47a297fb): dove il codice esaminato c'è ancora cito la riga dove sta oggi; dove b661e765 l'ha tolto lo dico e cito il punto che l'ha sostituito. I file di contesto non toccati dalla sessione (`gas.py`, `modules/telegram/bot.py`) e le parti invariate di `modules/sottofondo/__init__.py` e `modules/notte/notte.py` hanno le stesse righe di allora.

Review #1038 del diff staged sul ramo `claude/notte-resoconto-sottofondo` (base 4dbcacca, 3 file, +274/−8). L'impronta sha256 del diff staged è 8c0ce216…3e25274: la stessa prima e dopo la review, quindi la review vale per questo diff. Ho usato il numero 1038 perché #1036 e #1037 sono già usati sul ramo della #515.

Letture obbligatorie fatte: CLAUDE.md, reports/stato_progetto.md (Grep mirato), .claude/agents/memoria_revisore.md (testa, coda e lezioni su lista bianca, notte, Telegram).

**Elementi del diff esaminati**
1. `modules/sottofondo/__init__.py:1985` — `resoconto` raccoglie i compiti finiti nelle ultime 24 ore, quanti sono in corso e in coda e se la coda è in pausa. Rischi esaminati:
   - Effetti collaterali: nessuno. Legge soltanto, non crea la chiave e non ripulisce la cartella.
   - File estranei: esclusi. I file `.tmp.*` non finiscono in `*.json`; piano, passi e pausa hanno un id diverso dal nome del file.
   - Errori: un errore dà `{"non_letto": True}` (oggi `modules/sottofondo/__init__.py:2016`), mai un crash.
   - Esito: ok.
2. `modules/sottofondo/__init__.py:2010` — a 6043a56d qui c'era `finiti[-RESOCONTO_VOCI_MAX:]`, che tagliava una lista di compiti finiti, non la cronologia dei messaggi: non violava il Wall of Shame (§5). b661e765 ha tolto la lista e il taglio; al loro posto c'è il conteggio `conti[job["stato"]] += 1`. Esito: ok.
3. `modules/sottofondo/__init__.py:2003` — controllo che l'id dentro il file sia uguale al nome del file. Il mutante che lo toglie muore. Esito: ok.
4. `modules/sottofondo/__init__.py:2012` — a 6043a56d c'era `_titolo_mostrabile`: titolo solo se `compito_pulito`. b661e765 l'ha tolto: oggi `resoconto` restituisce solo numeri (`modules/sottofondo/__init__.py:2012`, docstring in `modules/sottofondo/__init__.py:1988`). Sul codice esaminato: il mutante che toglieva `compito_pulito` muore; il file falso «pulito» senza firma valida resta senza titolo. Il campo `pulito` sopravvive alle scritture finali (`job.update` in `_esegui`); sopra la #515 lo rifirma `_scrivi_compito`, e `letto_a_voce` non è tra i campi firmati. Esito: ok tecnicamente, riserva R-1038-1.
5. `modules/notte/notte.py:565` — `righe_sottofondo` a lista bianca:
   - conteggi con `_intero` (bool e stringhe valgono 0; oggi `modules/notte/notte.py:575`);
   - esiti solo ok/ko;
   - titolo solo se è testo su una riga entro 200 caratteri, sennò frase fissa.
   Gli ultimi due punti (elenco delle voci e `_titolo_sottofondo`) li ha tolti b661e765: oggi la funzione ignora voci e titoli (prova a HEAD: `tests/test_unit_notte.py:3655`). Sul codice esaminato i mutanti su limite 200, filtro dell'esito, riga «non letti» e riga «altri prima» muoiono. Esito: ok.
6. `modules/notte/notte.py:542` — a 6043a56d con `solo_conteggi` la sezione usciva senza titoli (`titoli=not solo_conteggi`); il mutante muore. Oggi la sezione è la stessa nei due formati (parametro `titoli` tolto da b661e765). Esito: ok.
7. `modules/notte/notte.py:1502` — `esegui_notte` passa `_resoconto_sottofondo(root)` in decima posizione: l'ordine coincide con la firma di `_notifica_telegram`. Gli altri due percorsi (tetto duro, eccezione) mandano solo testo fisso. Esito: ok.
8. `modules/notte/notte.py:915` — il ripiego a soli conteggi passa `sottofondo`. Una prova con 120 compiti conferma che restano solo i numeri, ma a 6043a56d nessun test lo copriva (mutante vivo). Esito: riserva R-1038-2. (A HEAD il test aggiunto da b661e765 è `tests/test_unit_notte.py:3687`, giudicato nella review #1039.)
9. `tests/test_unit_notte.py:3614` — a 6043a56d l'helper `_compito_finito` sceglieva il modo di scrittura con `hasattr(_sf, "_scrivi_compito")`. b661e765 l'ha sostituito con l'helper `_compito`, che cito qui. Esito: riserva cosmetica R-1038-4.
10. `tests/test_unit_notte.py:3709` — giro completo con Telegram finto. A 6043a56d controllava: titolo presente, risposta non fidata assente; oggi controlla i soli numeri e l'assenza di titolo e risposta. Esito: ok.
11. Contesto: `gas.py:6276`, il titolo è l'argomento `compito` che il modello scrive nella chiamata `in_sottofondo`. Contesto: `modules/sottofondo/__init__.py:619`, gli avvisi del sottofondo mandano già il titolo, anche dei compiti contaminati.

**Prove fatte** (sul diff di 6043a56d)
- Suite notte + sottofondo + telegram_voce in ambiente pulito (`env -i`): 841 passed.
- Diff applicato sopra la testa della #515 (d3c916b4) in un worktree pulito: 852 passed.
- 12 mutanti:
  - 8 uccisi;
  - vivi: fallback senza `sottofondo` (R-1038-2); `or`→`and` nella condizione della riga «/coda» (oggi `modules/notte/notte.py:585`); `\t` tolto dal controllo del titolo (`_titolo_sottofondo`, tolto da b661e765); `bool(fila) and` in `modules/sottofondo/__init__.py:2013` (equivalente: lo stesso controllo c'è già in `modules/notte/notte.py:580`).

**Finding**
- **R-1038-1 MEDIA** — Il titolo dei compiti puliti entra nel messaggio del mattino, contro la decisione dell'operatore del 2026-12-10 scritta in `modules/notte/notte.py:92`: «MAI testo prodotto dal modello o arrivato da terzi … nemmeno filtrato».
  - Il titolo non sono «parole dell'operatore»: è l'argomento che il modello scrive a finestra pulita (`gas.py:6276`). Per il limite della decisione 12 può contenere testo di terzi incollato dall'operatore. Telegram rende toccabili link, @menzioni e /comandi.
  - Il rischio in più è minimo, perché gli avvisi mandano già lo stesso titolo (anche dei contaminati). Ma estendere la lista bianca è una decisione dell'operatore. Con questa MEDIA aperta la PR non si mergia da sola: l'operatore deve scegliere.
    - (a) Sì ai titoli dei compiti puliti: scrivere l'eccezione nella docstring del modulo (`modules/notte/notte.py:85-94`, oggi falsa) e tra le decisioni di stato_progetto.
    - (b) No: nessun titolo, solo «compito N» con l'esito; resta tutto il resto.
  - In entrambi i casi vanno corrette le docstring «parole dell'operatore» di `righe_sottofondo` e `_titolo_mostrabile` (a HEAD sostituite dalle docstring in `modules/notte/notte.py:567` e `modules/sottofondo/__init__.py:1988`). Ogni modifica richiede una nuova review.
- **R-1038-2 BASSA** — Il ripiego a soli conteggi (`modules/notte/notte.py:915`) non ha test: il mutante che toglie `sottofondo=` sopravvive (629 passed). Inoltre i titoli (fino a circa 1000 caratteri) possono far superare i 4096 caratteri a un messaggio che prima ci stava. In quel caso il ripiego perde anche le righe dei compiti della notte. Meglio togliere prima solo i titoli (`titoli=False`), poi passare ai soli conteggi.
- **R-1038-3 BASSA** — La riga «Per vederli o fermarli: /coda e /ferma» (a HEAD sostituita da `modules/notte/notte.py:586`) mette «/ferma» toccabile in un messaggio che l'operatore legge ogni giorno. Un tocco ferma il compito in corso e svuota la coda senza conferma (`modules/telegram/bot.py:786`). Basta lasciare «/coda»: la sua risposta spiega già /ferma (`modules/sottofondo/__init__.py:1495`).
- **R-1038-4 COSMETICA** — L'helper con `hasattr` va semplificato dopo il merge della #515 (a HEAD sostituito da `tests/test_unit_notte.py:3614`). `fine: float = None` va scritto `Optional[float]`. «compito N» numera la posizione tra i 10 mostrati, non tra tutti i compiti del giorno. Due mutanti vivi senza conseguenze (la condizione `or` della riga «/coda», oggi `modules/notte/notte.py:585`, e il `\t`).

**Rischi esplicitamente esclusi**
- Comportamento sul Mac (timer launchd alle 03:00, chiave vera, Telegram vero) e resa dei titoli nel client Telegram: non verificati, non riproducibili qui.
- Non ho riesaminato se «pulito» escluda davvero ogni testo di terzi (pin della memoria con dati dei lead nel messaggio di sistema, limite della decisione 12): la definizione viene da #513/#514, già revisionate.
- Suite del kernel non lanciata: gas.py non è toccato e nessun test del kernel usa le funzioni cambiate (grep).
- In questa riemissione non ho rifatto la review né rilanciato le prove: ho solo rimappato le citazioni da 6043a56d a HEAD confrontando i due commit.

**Da sapere per il chiamante** (come al momento della review #1038)
1. Memoria: avevo scritto la riga #1038 e 2 lezioni in `.claude/agents/memoria_revisore.md`; lo script di commit era stato bloccato dal gate. Oggi risulta committata (4a70eb88).
2. Incidente mio: avevo applicato il diff per errore sul worktree `/tmp/claude-0/s/503663808920/scratchpad/wt515`, di un'altra sessione (ramo `claude/sottofondo-coda-firma`), con modifiche non committate in `modules/sottofondo/__init__.py`, `reports/stato_progetto.md` e `tests/test_unit_sottofondo.py`. Ho tolto solo il mio diff con `git apply -R`; le modifiche di quella sessione restano. Ci ho però lanciato le suite (solo file di cache). Conviene avvisare chi lavora sulla #515.
3. Con R-1038-1 MEDIA aperta la PR richiedeva il «mergia» dell'operatore, dopo la sua scelta tra (a) e (b).

---

Commit b661e765 (= 73174688, solo numeri, riserve #1038): review #1039, verdetto integrale:

## VERDETTO: APPROVATO CON RISERVE

Review #1039 (la #1038 è già usata due volte). Ho revisionato il diff staged in `/tmp/claude-0/s/503663808920/scratchpad/wtnotte`, ramo `claude/notte-resoconto-sottofondo`, HEAD 4a70eb88: 3 file, +85/−150. Lo sha256 del diff è 8c78ddd5 e non è cambiato tra inizio e fine review. Il worktree coincide con l'indice.

Letture fatte prima della review: CLAUDE.md (sez. 5 e la regola della lista bianca), reports/stato_progetto.md (letto per parti), la coda di .claude/agents/memoria_revisore.md.

**Elementi del diff esaminati**
- `modules/sottofondo/__init__.py:1985`: `resoconto` restituisce ora solo numeri: ok, ko, in_corso, in_fila, in_pausa. Rischio esaminato: un titolo, una risposta o un errore che finisce nei dati.
  - Esito: ok. Il test controlla l'uguaglianza esatta del dizionario, quindi il mutante che rimette i titoli nei dati muore.
  - Il try/except con `logging.warning` e il ritorno `{"non_letto": True}` sono rimasti (regola §9). Il mutante che restituisce None al posto di `non_letto` muore.
  - Unico chiamante: `modules/notte/notte.py:595`.
- `modules/sottofondo/__init__.py:2010`: il conteggio accetta solo file con id uguale al nome, stato ok/ko e una data di fine leggibile e dentro le 24 ore. Rischio esaminato: contare file estranei o vecchi.
  - Esito: ok. Muoiono i mutanti che tolgono il controllo id≠nome, tolgono la finestra, riducono l'except del float o fanno contare a in_fila tutti i file.
- `modules/notte/notte.py:565`: `righe_sottofondo` ha perso il parametro `titoli` e scrive solo frasi fisse e numeri interi. Rischio esaminato: testo del modello nel messaggio del mattino, contro la decisione dell'operatore del 10-12.
  - Esito: ok. R-1038-1 è chiusa: ho cercato «parole dell'operatore» in notte, sottofondo e gas.py e non c'è più. La docstring del modulo (`modules/notte/notte.py:92`) dice già «MAI testo prodotto dal modello».
- `modules/notte/notte.py:586`: il messaggio dice solo «Per vederli: /coda». Rischio esaminato: «/ferma» toccabile ogni mattina.
  - Esito: ok. R-1038-3 è chiusa: il mutante che rimette «/ferma» muore, e lo stesso vale per quelli «/coda sempre» e «pausa senza coda» (`modules/notte/notte.py:580`).
- `modules/notte/notte.py:542` e il ripiego (citazione di contesto) a `modules/notte/notte.py:912`. Rischio esaminato: la sezione persa quando il messaggio sfora i 4096 caratteri.
  - Esito: ok. R-1038-2 è chiusa: muoiono i mutanti «ripiego senza `sottofondo=`» e «solo_conteggi senza sezione».
  - `tests/test_unit_notte.py:3687` è ermetico: la fixture autouse della riga 37 toglie `GAS_NOTTE_TELEGRAM`.
- `tests/test_unit_notte.py:3614`: helper `_compito` senza `hasattr` e con `Optional[float]`. Esito: ok, R-1038-4 è chiusa.

**Prove**
- 841 passed su indice e su HEAD, nelle suite notte, sottofondo e telegram_voce. Il numero coincide perché sono stati tolti 5 test e aggiunti 5.
- 853 passed sulla #515 committata (c165af82) con sopra la somma della fetta (6043a56d + staged), provata in una cartella esportata e non nel suo worktree.
- Tutte le prove sono state fatte su copie esportate, poi rimosse.

**Finding**
- R-1039-1 COSMETICA: alcuni mutanti sopravvivono, ma sono equivalenti o quasi.
  - Senza `isfinite` in `modules/sottofondo/__init__.py:2010` conterebbe un file con fine «inf»; il test prova solo «nan», che il confronto esclude già.
  - `in_corso is True` sostituito da `bool(...)`: il kernel dà sempre un bool.
  - Il file ATTIVO non saltato viene escluso comunque dal controllo id≠nome.
  - `bool(fila) and` nel resoconto è già coperto in `righe_sottofondo`.
- R-1039-2 COSMETICA: pulizia del test.
  - In `tests/test_unit_notte.py` ci sono tre righe vuote prima della sezione.
  - `from typing import Optional` sta a metà file (`tests/test_unit_notte.py:3609`).
  - `import modules.telegram.bot as bot` dentro il test del ripiego doppia `_tg`, già importato in testa.
- R-1039-3 COSMETICA: l'elenco chiuso «Ci entrano solo» della docstring del modulo (`modules/notte/notte.py:87`) non nomina i conteggi del sottofondo. Sono coperti da «numeri del kernel», ma nominarli renderebbe la lista bianca chiara da sola.

Coerenza col progetto: nessuno slicing della history, nessun output di tool simulato, guardrail non toccati (cap 10 iterazioni, `_get_window`, cap di output, memoria). La fetta toglie superficie invece di aggiungerne. La domanda a M1 sui titoli come eccezione resta aperta: se l'operatore dice sì, è una fetta a parte, con la decisione scritta nella sua fonte. Non è un finding di questo diff, ma va tracciata in stato_progetto.

**Rischi esclusi**
- Non ho verificato come Telegram mostra il messaggio (comando «/coda» toccabile, emoji): qui non c'è un Telegram vero.
- pyflakes e ruff non sono installati in questo ambiente: import e righe vuote li ho controllati a occhio, la sintassi con `ast.parse`.
- Non ho eseguito la suite del kernel: il diff non tocca gas.py e `resoconto` ha come unico chiamante notte.
- Durante due esecuzioni sono comparse righe del proxy con connessioni fallite (verso l'host «x» e verso cas-server.xethub.hf.co). Non si riproducono rilanciando le suite da sole né su HEAD: le attribuisco ad altri processi della sandbox, non al diff.

**Memoria**
- Riga contatore #1039 e una lezione (rumore del proxy da non attribuire al diff senza riprova) aggiunte in coda a `/tmp/claude-0/s/503663808920/scratchpad/wtnotte/.claude/agents/memoria_revisore.md`.
- Il file è NON committato e NON in staging, come chiesto: lo committi tu.
- L'indice staged non è stato toccato (sha256 sempre 8c78ddd5).

## §5 DELTA TEST DEL MOTORE

- `tests/test_unit_notte.py`: 7 test nuovi della sezione e del resoconto (funzioni di test 181 → 188; 279 → 286 passed, contati dalla verifica esterna #516); notte + sottofondo + Telegram voce 841 passed prima del rebase (sottofondo di main 4dbcacca).
- Con la #515 (c165af82) sotto: 853 passed (prova del revisore #1039).
- Dopo il rebase su main e5734853 (#515 mergiata): notte + sottofondo + Telegram voce + cancello 1707 passed.
- Kernel (`tests/test_unit_kernel.py`): non rilanciato, `gas.py` non è toccato e nessun test del kernel usa le funzioni cambiate.
- Nessun FAIL.

## §6 STATO CI

Check sulla testa c546e773 (`gh api repos/Gasss23/Gas/commits/c546e773/check-runs`), alla scrittura:

```
verifica-bot completed failure NON approvata (check verifica-bot: failure, definitivo su questo SHA)
esito completed success null
verifica completed success null
smista completed success null
unit-suite in_progress null null
handoff-check completed success null
```

- c546e773: verifica-bot failure per falso rosso (verdetto del bot APPROVATO CON RISERVE con una BASSA e una COSMETICA; il classificatore ha letto come gravità la parola media, scritta in maiuscolo dal bot nel corpo della V-2, vedi §7); handoff-check success; unit-suite in corso.
- Prima del rebase: 4a70eb88 run 50333166224 (unit-suite success, handoff-check failure atteso, handoff non ancora scritto); 47a297fb run 50340801846; 6ebb1150 superata dal rebase.
- a0449a20, 15ae0b1d, 73174688, 735753a8, 52cc37fb: nessuna run propria (pushati insieme alla testa c546e773, che li contiene).
- Commit di fine-task che contiene questo file (testa nuova per un nuovo giro del bot): run non ancora disponibile alla scrittura dell'handoff.

## §7 RISERVE APERTE

- R-1039-1 COSMETICA: mutanti equivalenti vivi (`isfinite` con fine «inf» non provata, `in_corso is True`, file ATTIVO, `bool(fila)` doppio).
- R-1039-2 COSMETICA: pulizia del test (righe vuote, import a metà file, `bot` doppio di `_tg`).
- R-1039-3 COSMETICA: la docstring del modulo notte non nomina i conteggi del sottofondo tra quelli ammessi.
- Decisione facoltativa dell'operatore: titoli dei compiti puliti (decisione 14 nello stato).
- Verifica esterna #516 su c546e773 (issuecomment-7847243788): V-1 BASSA frase «coda in pausa dopo un compito non riuscito» falsa con il registro illeggibile; V-2 BASSA «fine» nel futuro lontano contata; V-3 COSMETICA numero #1038 doppio; V-4 COSMETICA numeri dei test (corretti nel §5).
- Bot su c546e773 (pullrequestreview-6414437788): APPROVATO CON RISERVE, V-1 BASSA (= V-1 della verifica esterna), V-2 COSMETICA (numero #1038 doppio); check failure per falso rosso del classificatore, rimedio testa nuova.
- Chiuse: R-1038-1 (titoli tolti), R-1038-2, R-1038-3, R-1038-4 (nello stato chiamate R-1038-516-n).
- Nello stato anche le riserve nuove della #515 (bot e verifica esterna su c165af82), scritte qui per non far ripartire i controlli della #515.

## §8 VERDETTO ORIGINALE DELLA REVIEW #1038 (citazioni valide al commit 6043a56d)

Integrale, sostituito nel §4 dalla riemissione delle citazioni (in un blocco di codice perché non apra un secondo verdetto):

```
## VERDETTO: APPROVATO CON RISERVE

Review #1038 del diff staged sul ramo `claude/notte-resoconto-sottofondo` (base 4dbcacca, 3 file, +274/−8). L'impronta sha256 del diff staged è 8c0ce216…3e25274: la stessa prima e dopo la review, quindi la review vale per questo diff. Ho usato il numero 1038 perché #1036 e #1037 sono già usati sul ramo della #515.

Letture obbligatorie fatte: CLAUDE.md, reports/stato_progetto.md (Grep mirato), .claude/agents/memoria_revisore.md (testa, coda e lezioni su lista bianca, notte, Telegram).

**Elementi del diff esaminati**
1. `modules/sottofondo/__init__.py:2000` — `resoconto` raccoglie i compiti finiti nelle ultime 24 ore, quanti sono in corso e in coda e se la coda è in pausa. Rischi esaminati:
   - Effetti collaterali: nessuno. Legge soltanto, non crea la chiave e non ripulisce la cartella.
   - File estranei: esclusi. I file `.tmp.*` non finiscono in `*.json`; piano, passi e pausa hanno un id diverso dal nome del file.
   - Errori: un errore dà `{"non_letto": True}`, mai un crash.
   - Esito: ok.
2. `modules/sottofondo/__init__.py:2028` — `finiti[-RESOCONTO_VOCI_MAX:]` taglia una lista di compiti finiti, non la cronologia dei messaggi. Non viola il Wall of Shame (§5). Esito: ok.
3. `modules/sottofondo/__init__.py:2019` — controllo che l'id dentro il file sia uguale al nome del file. Il mutante che lo toglie muore. Esito: ok.
4. `modules/sottofondo/__init__.py:1986` — `_titolo_mostrabile`: titolo solo se `compito_pulito`. Il mutante che lo toglie muore; il file falso «pulito» senza firma valida resta senza titolo. Il campo `pulito` sopravvive alle scritture finali (`job.update` in `_esegui`); sopra la #515 lo rifirma `_scrivi_compito`, e `letto_a_voce` non è tra i campi firmati. Esito: ok tecnicamente, riserva R-1038-1.
5. `modules/notte/notte.py:576` — `righe_sottofondo` a lista bianca:
   - conteggi con `_intero` (bool e stringhe valgono 0);
   - esiti solo ok/ko;
   - titolo solo se è testo su una riga entro 200 caratteri, sennò frase fissa.
   I mutanti su limite 200, filtro dell'esito, riga «non letti» e riga «altri prima» muoiono. Esito: ok.
6. `modules/notte/notte.py:543` — con `solo_conteggi` la sezione esce senza titoli. Il mutante muore. Esito: ok.
7. `modules/notte/notte.py:1525` — `esegui_notte` passa `_resoconto_sottofondo(root)` in decima posizione: l'ordine coincide con la firma di `_notifica_telegram`. Gli altri due percorsi (tetto duro, eccezione) mandano solo testo fisso. Esito: ok.
8. `modules/notte/notte.py:938` — il ripiego a soli conteggi passa `sottofondo`. Una prova con 120 compiti conferma che restano solo i numeri, ma nessun test lo copre (mutante vivo). Esito: riserva R-1038-2.
9. `tests/test_unit_notte.py:3619` — l'helper `_compito_finito` sceglie il modo di scrittura con `hasattr(_sf, "_scrivi_compito")`. Esito: riserva cosmetica R-1038-4.
10. `tests/test_unit_notte.py:3729` — giro completo con Telegram finto: titolo presente, risposta non fidata assente. Esito: ok.
11. Contesto: `gas.py:6276`, il titolo è l'argomento `compito` che il modello scrive nella chiamata `in_sottofondo`. Contesto: `modules/sottofondo/__init__.py:619`, gli avvisi del sottofondo mandano già il titolo, anche dei compiti contaminati.

**Prove fatte**
- Suite notte + sottofondo + telegram_voce in ambiente pulito (`env -i`): 841 passed.
- Diff applicato sopra la testa della #515 (d3c916b4) in un worktree pulito: 852 passed.
- 12 mutanti:
  - 8 uccisi;
  - vivi: fallback senza `sottofondo` (R-1038-2), `or`→`and` alla riga 608, `\t` tolto dal controllo, `bool(fila) and` in `modules/sottofondo/__init__.py:2036` (equivalente: lo stesso controllo c'è già in `modules/notte/notte.py:604`).

**Finding**
- **R-1038-1 MEDIA** — Il titolo dei compiti puliti entra nel messaggio del mattino, contro la decisione dell'operatore del 2026-12-10 scritta in `modules/notte/notte.py:92`: «MAI testo prodotto dal modello o arrivato da terzi … nemmeno filtrato».
  - Il titolo non sono «parole dell'operatore»: è l'argomento che il modello scrive a finestra pulita (`gas.py:6276`). Per il limite della decisione 12 può contenere testo di terzi incollato dall'operatore. Telegram rende toccabili link, @menzioni e /comandi.
  - Il rischio in più è minimo, perché gli avvisi mandano già lo stesso titolo (anche dei contaminati). Ma estendere la lista bianca è una decisione dell'operatore. Con questa MEDIA aperta la PR non si mergia da sola: l'operatore deve scegliere.
    - (a) Sì ai titoli dei compiti puliti: scrivere l'eccezione nella docstring del modulo (`modules/notte/notte.py:85-94`, oggi falsa) e tra le decisioni di stato_progetto.
    - (b) No: nessun titolo, solo «compito N» con l'esito; resta tutto il resto.
  - In entrambi i casi vanno corrette le docstring «parole dell'operatore» (`modules/notte/notte.py:580` e `modules/sottofondo/__init__.py:1988`). Ogni modifica richiede una nuova review.
- **R-1038-2 BASSA** — Il ripiego a soli conteggi (`modules/notte/notte.py:938`) non ha test: il mutante che toglie `sottofondo=` sopravvive (629 passed). Inoltre i titoli (fino a circa 1000 caratteri) possono far superare i 4096 caratteri a un messaggio che prima ci stava. In quel caso il ripiego perde anche le righe dei compiti della notte. Meglio togliere prima solo i titoli (`titoli=False`), poi passare ai soli conteggi.
- **R-1038-3 BASSA** — `modules/notte/notte.py:609` mette «/ferma» toccabile in un messaggio che l'operatore legge ogni giorno. Un tocco ferma il compito in corso e svuota la coda senza conferma (`modules/telegram/bot.py:786`). Basta lasciare «/coda»: la sua risposta spiega già /ferma (`modules/sottofondo/__init__.py:1495`).
- **R-1038-4 COSMETICA** — L'helper con `hasattr` va semplificato dopo il merge della #515. `fine: float = None` va scritto `Optional[float]`. «compito N» numera la posizione tra i 10 mostrati, non tra tutti i compiti del giorno. Due mutanti vivi senza conseguenze (riga 608, `\t`).

**Rischi esplicitamente esclusi**
- Comportamento sul Mac (timer launchd alle 03:00, chiave vera, Telegram vero) e resa dei titoli nel client Telegram: non verificati, non riproducibili qui.
- Non ho riesaminato se «pulito» escluda davvero ogni testo di terzi (pin della memoria con dati dei lead nel messaggio di sistema, limite della decisione 12): la definizione viene da #513/#514, già revisionate.
- Suite del kernel non lanciata: gas.py non è toccato e nessun test del kernel usa le funzioni cambiate (grep).

**Da sapere per il chiamante**
1. Memoria: ho scritto in `/home/user/Gas/.claude/agents/memoria_revisore.md` la riga #1038 e 2 lezioni. Non è committata: `bash scripts/commit_memoria_revisore.sh` è stato bloccato dal gate perché il marcatore `.review_ok` non è ancora rigenerato. Ora risulta come modifica non in staging; va committata dopo `bash scripts/segna_review_ok.sh`, oppure con /fine-task.
2. Incidente mio: ho applicato il diff per errore sul worktree `/tmp/claude-0/s/503663808920/scratchpad/wt515`. Era già esistente, di un'altra sessione (ramo `claude/sottofondo-coda-firma`), con modifiche non committate in `modules/sottofondo/__init__.py`, `reports/stato_progetto.md` e `tests/test_unit_sottofondo.py`. Ho tolto solo il mio diff con `git apply -R`; le modifiche di quella sessione restano. Ci ho però lanciato le suite (solo file di cache). Conviene avvisare chi lavora sulla #515.
3. Con R-1038-1 MEDIA aperta la PR richiede il «mergia» dell'operatore, dopo la sua scelta tra (a) e (b).
```

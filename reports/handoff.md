# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-29 — comandi sul Mac: note basse della #570 (sotto-chat di M1; PR #572)

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #572 (https://github.com/Gasss23/Gas/pull/572): dopo CI, bot, verifica esterna e secondo passaggio di M1. È una fetta di sicurezza e tocca `scripts/` (solo il LEGGIMI). Non è urgente: serve prima del primo lavoro vero nella gabbia.
2. **Prova di revoca del token di Claude**, prima del primo lavoro vero (passi in `scripts/gabbia/LEGGIMI.md`): se un token non si può revocare, il rischio che esca dalla gabbia diventa MEDIA e ci si ferma.
3. Regola di merge per il codice di Gas (§8 della proposta): il merge resta all'operatore anche col verdetto pulito. Raccomandazione: sì.
4. Account GitHub di Gas, solo se si vuole usare `/proponi_…` (passi in `scripts/gabbia/LEGGIMI.md`).

---

## §1 SCOPE & ESITO FETTE

Tutto nel commit ba399e67. Fonti: secondo passaggio di M1 su 75211eb3 (https://github.com/Gasss23/Gas/pull/570#issuecomment-8174030173), bot su ea49c61e (https://github.com/Gasss23/Gas/pull/570#pullrequestreview-6540103781), verifica esterna su 75211eb3 (https://github.com/Gasss23/Gas/pull/570#issuecomment-8174318732) e su ea49c61e (https://github.com/Gasss23/Gas/pull/570#issuecomment-8174968179), review #1149-G.

- **S-1 BASSA di M1** (V-3 BASSA della verifica esterna su ea49c61e): `CHIUSA`. Con `/blocca` e `/sblocca` a modifiche già raccolte, diff e scheda si tolgono e l'esito è «bloccato».
- **R-1149G-1 BASSA**: `CHIUSA`. Se il kill di `/blocca` colpisce la pulizia della copia, si pulisce una seconda volta; solo dopo `/blocca`.
- **V-1 BASSA del bot** (V-2 BASSA delle due verifiche esterne): `CHIUSA`. Il test aspetta il filo preciso, non il numero dei fili.
- **S-2 COSMETICA di M1** (V-4 del bot, V-5 della verifica esterna su ea49c61e): `CHIUSA`. `incompleto` dev'essere vero o falso; una scheda di prima della #570 è rifiutata.
- **S-3 COSMETICA di M1**: `CHIUSA`. `/blocca` dice se non ha potuto segnare il lavoro in corso.
- **S-4 COSMETICA di M1**: `CHIUSA`. `/sblocca` riporta a adesso i segni con la data nel futuro, se non c'è un lavoro in chiusura.
- **Cosmetiche**: `CHIUSE`. Diario di una copia rimasta (V-3 del bot, V-5 e V-4 delle verifiche esterne), docstring di `proposta.py` (V-2 del bot), riga del log per l'uscita 1 e testo della PR sui file esclusi (V-3 e V-4 della verifica esterna su 75211eb3), LEGGIMI (R-1149G-2).
- **`stato_progetto.md`, `stato_storico.md`, `bacheca.md` e `roadmap.md`** partono da quelli della #571 (6650a894), ancora aperta, per ridurre i conflitti fra le due. Quella che si mergia per seconda va riallineata nei report.

---

## §2 GIT DIFF --STAT (sessione)

BASE = b3ab3421 (merge-base con main).

```
 .claude/agents/memoria_revisore.md |   5 +++++
 modules/gabbia/lavoro.py           |  50 ++++++++++++++++++++++++++++++++++++++++----------
 modules/gabbia/proposta.py         |  16 +++++++++-------
 reports/bacheca.md                 |   1 +
 reports/diff_sessione.md           |  12 +++++-------
 reports/handoff.md                 | n/d
 reports/roadmap.md                 |   2 +-
 reports/stato_progetto.md          |  30 +++++++++++++++++++-----------
 reports/stato_storico.md           |   8 ++++++++
 reports/ultimo_report.md           |  46 ++++++++++++++++++++++------------------------
 scripts/gabbia/LEGGIMI.md          |   3 ++-
 tests/test_unit_gabbia_lavoro.py   | 117 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++-----
 tests/test_unit_gabbia_proposta.py |  13 ++++++++-----
```

NB: la riga di `reports/handoff.md` porta `n/d` (il suo conteggio non è misurabile mentre si scrive) e la riga di totale è tolta (regola «n/d», decisione dell'operatore del 24-10).

## §3 GIT LOG --ONELINE (sessione)

```
ba399e67 fix(gabbia): /blocca non lascia modifiche né copie neanche a lavoro quasi finito; note basse della #570
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

Commit ba399e67: review #1149-G e #1153-G su versioni di prima, mai messe in un commit (la #1149-G era nata per la #570), e #1154-G su quella committata. Verdetti integrali; tolte solo le note per chi committa, che il revisore ha messo fuori dal verdetto.

Review #1149-G:

## VERDETTO: APPROVATO CON RISERVE

Review #1149-G — PR #570, le tre note del bot su 75211eb3 (pullrequestreview-6539781157). Diff in stage di `claude/mac-gabbia-fetta7`: 3 file, +27/−10, sha256 03a0c78aabb363e100789344126598a75593eb413aa97b513b8300b620f84efe, uguale prima e dopo la review. V-1, V-2 e V-3 sono chiuse. Nessuna ALTA o MEDIA: una BASSA, che c'era già prima di questo diff, e una COSMETICA.

**Caccia ai test instabili** (4 processori, da root)
- Le tre suite della gabbia intere, con carico 10: 8 giri su 8 verdi.
- I soli test a tempo di lavori e PR, con carico 20: 35 giri su 36.
- I test a tempo della sonda, con carico 20: 30 su 30.
- L'unico caduto è `test_blocca_durante_il_lavoro`, che non è delle ultime due fette. Non è il test a essere fragile: ha trovato una corsa vera nel codice (R-1149G-1).

**Elementi esaminati**
- `modules/gabbia/lavoro.py:607` — il diario di una copia rimasta non si cancella — rischio: tenere diari per sempre — ok: tolta la copia, al giro dopo se ne va anche lui.
- `modules/gabbia/lavoro.py:1033` — il filo ha un nome — ok: serve solo a riconoscerlo.
- `tests/test_unit_gabbia_lavoro.py:1262` — il test aspetta il filo preciso — rischio: aspettare quello di un altro test — ok, solo quel test ne crea uno vero.
- `modules/gabbia/proposta.py:16` — docstring sulle raccolte incomplete — ok, corrisponde al codice.

**Riserve**
- **R-1149G-1 BASSA** (`modules/gabbia/lavoro.py:704`): `/blocca` può uccidere la pulizia della copia.
  - Prima scrive lo STOP, poi lancia il kill. Se il lavoro vede subito lo STOP e comincia a svuotare la copia, il kill che arriva dopo colpisce la pulizia, e la copia resta sul disco.
  - Riprodotto a comando ritardando il kill. Il danno è piccolo: il messaggio dice che la copia è rimasta, e il lavoro dopo la toglie. Ma può far rossa la CI, 1 volta su 36 sotto carico.
  - Correzione provata: svuotare una seconda volta se la prima non riesce. Zero copie rimaste, e i 324 test dei lavori restano verdi. Il test alla riga dopo pretende una sola pulizia (`tests/test_unit_gabbia_lavoro.py:218`): va detto che possono essere due.
- **R-1149G-2 COSMETICA** (`scripts/gabbia/LEGGIMI.md:166`): dice che il diario si cancella dopo sette giorni. Ora fa eccezione quello di una copia che non si è potuta togliere: basta aggiungerlo.

**Prove fatte** (in copie esportate dall'indice)
- Suite gabbia_lavoro e gabbia_proposta, senza carico: 482 passed, 1 skipped.
- 4 mutanti miei, ognuno lanciato 5 volte: sempre uccisi.

**Coerenza col progetto**: chiude note basse e toglie un'instabilità dai test. Nessuno slicing della cronologia, nessun output simulato, guardrail del kernel non toccati, eccezioni intercettate (§9).

**Rischio escluso, non verificato**
- Quanto spesso la corsa della R-1149G-1 capita sul Mac vero, dove il kill passa da `sudo` e può essere più lento.
- Kernel non rilanciato: `gas.py` non cambia.
- Il giro da utente senza privilegi: la mia cartella di prova è chiusa a tutti tranne root.

Review #1153-G:

## VERDETTO: APPROVATO CON RISERVE

Review #1153-G — note basse della #570. Ramo `claude/mac-gabbia-note570` su main b3ab3421, in stage. 6 file, hash 0f88f713c3a4cff6baef9970a0fa36e930ef7906e1ba0575beb4f33f13073eb3, uguale prima e dopo la review. Le note di M1, del bot, della verifica esterna e le due R-1149G risultano chiuse. Tre riserve, tutte COSMETICHE.

**Le tue quattro domande**
- **Finestre di tempo.** Ho lanciato `/blocca` e `/sblocca` in 250 istanti a caso del lavoro. In 155 casi `/blocca` era tornato prima della fine di `esegui`: non è mai rimasto un diff, una scheda o una copia. Dopo l'ultimo controllo resta solo l'uscita da `esegui`. Un `/blocca` che arriva mentre Gas manda già il messaggio finale non ferma l'offerta di `/proponi_`: il lavoro è finito e la PR vuole comunque il tocco dell'operatore.
- **`_butta_diff` può cancellare un lavoro buono?** Solo le modifiche del lavoro in corso, e solo se c'è lo STOP o un `/blocca` arrivato dopo la richiesta. Unica eccezione: un errore di lettura del segno proprio alla fine vale come «bloccato», quindi butta le modifiche. È coerente con la regola «nel dubbio ci si ferma» e molto improbabile.
- **Riportare a adesso i segni può liberare un lavoro?** Sì, in un caso raro: riserva R-1153G-1.
- **Test fragili.** Nessuna caduta: 42 giri con tre processi insieme e 32 giri con otto processi sullo stesso core.

**Elementi esaminati**
- `modules/gabbia/lavoro.py:712` — seconda pulizia della copia solo dopo `/blocca`. Rischio: copia rimasta, o tempo doppio senza motivo. Esito: ok.
- `modules/gabbia/lavoro.py:717` — ultimo controllo, dopo pulizia, kill e chiusura del proxy. Rischio: modifiche ancora proponibili. Esito: ok.
- `modules/gabbia/lavoro.py:858` — `_butta_diff` toglie prima la scheda e poi il diff, e svuota l'esito. Rischio: messaggio che parla ancora di modifiche. Esito: ok nel codice; riserva R-1153G-3 sul test.
- `modules/gabbia/lavoro.py:280` — `/sblocca` riporta a adesso i segni con la data nel futuro. Esito: riserva R-1153G-1.
- `modules/gabbia/lavoro.py:264` — avvisi di `/blocca`. Esito: riserva R-1153G-2.
- `modules/gabbia/lavoro.py:614` — il diario di una copia rimasta non si cancella. Rischio: diari che restano per sempre. Esito: ok, tolta la copia se ne va anche il diario.
- `modules/gabbia/proposta.py:143` — `incompleto` dev'essere un vero booleano. Rischio: schede normali rifiutate. Esito: ok, `_salva_diff` scrive sempre i due campi. Le schede di prima della #570 sono rifiutate, come voluto.
- `tests/test_unit_gabbia_lavoro.py:776` — `/blocca` a modifiche già salvate, in tre momenti. Esito: ok, cade se si toglie il controllo finale.

**Mutanti miei:** 14, di cui 12 uccisi. Dei due vivi, uno (l'ordine fra scheda e diff) non cambia niente di visibile; l'altro è la R-1153G-3.

**Riserve**
- **R-1153G-1 COSMETICA** (`modules/gabbia/lavoro.py:280`): se l'ora del Mac torna indietro fra `/blocca` e `/sblocca`, con un lavoro ancora in chiusura, il segno riportato a adesso diventa più vecchio della richiesta. Il lavoro finisce «finito», con le modifiche salvate. Riprodotto. Rimedio provato: riportare i segni solo se `not in_corso(root)`. I test di `/blocca`, `/ferma` e orologio restano verdi (56 passed).
- **R-1153G-2 COSMETICA** (`modules/gabbia/lavoro.py:264`): due avvisi incompleti.
  - Se falliscono sia il kill sia il segno, `/blocca` parla solo del kill e non dice di aspettare prima di `/sblocca`.
  - Se un segno futuro non si può riscrivere, `/sblocca` risponde comunque «Gabbia sbloccata: i lavori possono ripartire», ma i lavori nuovi restano fermi.
- **R-1153G-3 COSMETICA** (`modules/gabbia/lavoro.py:867`): nessun test controlla che `incompleto`, `lamentela`, `esclusi` e `quali_esclusi` tornino vuoti. Togliendoli dall'elenco la suite resta verde. In quel caso il messaggio direbbe «da controllare» e nominerebbe file di un lavoro buttato. Basta un test con una raccolta incompleta o con file esclusi, seguita da `/blocca`.

**Antipattern (CLAUDE.md §5):** nessun taglio della cronologia e nessun output di strumenti simulato. Tetti e guardrail non toccati.

**Rischio escluso, non verificato:**
- **macOS non provato:** `sudo`, l'utente `_gasprove` e il kill vero. Quasi tutti i test nuovi dei lavori usano `/proc`, quindi sul Mac si saltano.
- **Invio su Telegram:** dedotto dal codice, non provato.
- **Kernel, insieme largo e giro senza privilegi:** non rilanciati da me, come richiesto. Il loro esito non è in questo verdetto.

Review #1154-G:

## VERDETTO: APPROVATO

Review #1154-G — chiusura delle riserve R-1153G-1, R-1153G-2 e R-1153G-3. Ramo `claude/mac-gabbia-note570` su main b3ab3421, in stage. 6 file, hash bf1b23c2d978e2630a3b0c63f9d353b11f2605b2dcbb7a3440fc1d67dfa87bc8, uguale prima e dopo la review. Ho guardato la sola differenza dalla #1153-G: nel codice cambiano solo `blocca` e `sblocca`, e nei test solo `test_unit_gabbia_lavoro.py`. Le tre riserve sono chiuse, nessuna nuova.

**Elementi esaminati**
- `modules/gabbia/lavoro.py:264` — `/blocca` risponde «fermato» solo se sono riusciti sia il kill sia il segno, altrimenti somma gli avvisi. Rischio: un avviso perso o un falso «fermato». Esito: ok, **R-1153G-2 chiusa**. Con tutti e due falliti il messaggio li dice entrambi.
- `modules/gabbia/lavoro.py:284` — `/sblocca` riporta a adesso i segni futuri solo se non c'è un lavoro. Rischio: liberare un lavoro che doveva restare bloccato. Esito: ok, **R-1153G-1 chiusa**. La mia prova dell'orologio, che nella #1153-G finiva con le modifiche salvate, ora dà «bloccato» e nessun diff. Anche un segno che non si riscrive viene detto.
- `modules/gabbia/lavoro.py:283` — senza segni futuri `/sblocca` si comporta come prima, anche con un lavoro in corso. Esito: ok, provato.
- `tests/test_unit_gabbia_lavoro.py:795` — l'esito dopo `/blocca` è confrontato intero con uno vuoto, partendo da una raccolta incompleta con un file escluso. Rischio: test che non prova niente perché la frase sostituita nella raccolta non c'è. Esito: ok, la frase c'è una volta sola e il test cade se si toglie un campo. **R-1153G-3 chiusa**.
- `tests/test_unit_gabbia_lavoro.py:1291` — lucchetto preso e segno non riscrivibile. Esito: ok.

**Prove**
- `/blocca` e `/sblocca` in altri 80 istanti a caso: in 57 `/blocca` era tornato prima della fine di `esegui`, e non è mai rimasto niente.
- I 13 test toccati, ripetuti 10 volte: nessuna caduta.
- 8 mutanti su 8 uccisi.

**Limite noto, non una riserva:** se un lavoro non è mai partito e intanto l'ora del Mac torna indietro, resta un segno `partenza` con la data di domani. In quel caso `/sblocca` risponde «rimanda /sblocca fra un minuto» fino a quella data. Servono due guasti insieme, e l'errore è dal lato sicuro: la gabbia resta ferma.

**Antipattern (CLAUDE.md §5):** nessuno. Tetti e guardrail non toccati.

**Rischio escluso, non verificato:**
- **macOS non provato:** `sudo`, `_gasprove`, kill vero.
- **Suite complete** non rilanciate da me: né le tre della gabbia né kernel, insieme largo e giro senza privilegi.

## §5 DELTA TEST DEL MOTORE

Prima = main (b3ab3421), dopo = albero di ba399e67.

- `tests/test_unit_gabbia_lavoro.py`: `323 passed, 1 skipped` → `332 passed, 1 skipped`.
- `tests/test_unit_gabbia_proposta.py`: `158 passed` → `163 passed`.
- `tests/test_unit_gabbia.py`: `175 passed, 3 skipped`, invariato.
- Insieme largo (le suite `test_unit_` di telegram, sottofondo, claude_cli, gate, voce, voice, manutenzione, dotenv, richieste, web_proxy, web_cerca e gabbia, 20 file): `3764 passed, 5 skipped` → `3778 passed, 5 skipped`, sull'albero di ba399e67.
- gabbia + gabbia_lavoro + gabbia_proposta da utente senza privilegi (uid 65534): `658 passed, 2 skipped` → `672 passed, 2 skipped`, sull'albero di ba399e67.
- Kernel: `=== RIEPILOGO: 1471 PASS, 0 FAIL ===`, invariato, sull'albero di ba399e67.
- Mutanti: 16 sulla prima versione e 19 sulle righe cambiate dopo, tutti uccisi alla fine; uno era vivo al primo giro e ha chiesto un test in più.

## §6 STATO CI

Run sul ramo al momento della scrittura (`gh api repos/Gasss23/Gas/actions/runs?branch=claude/mac-gabbia-note570`):

```
52456704249 verifica-bot ba399e67 completed skipped
52456698729 CI ba399e67 in_progress -
```

- ba399e67: run propria, in corso alla scrittura dell'handoff.
- Commit di questo giro: run non ancora disponibile alla scrittura dell'handoff.

## §7 RISERVE APERTE

- Da fare su questa testa: CI, bot, verifica esterna, secondo passaggio di M1.
- Nessuna riserva aperta del revisore.
- Limite: se un lavoro lanciato non è mai partito e intanto l'ora del Mac torna indietro, `/sblocca` chiede di riprovare finché l'ora non raggiunge quella del lancio; verso sicuro.
- Limite: un `/ferma` mandato con l'ora del Mac tornata indietro dopo la richiesta del lavoro non lo ferma; `/blocca` sì.
- S-1 di M1 sulla #561, resto: il token di Claude della gabbia può uscire verso `github.com` e i registri; diventa MEDIA se non si può revocare, decisione 2 del §0.
- macOS (tempi veri dell'arresto), GitHub vero e Telegram vero non provati da qui.
- Le altre aperte sulla gabbia sono nella riga della #567 in `reports/stato_progetto.md`, «Riserve aperte».

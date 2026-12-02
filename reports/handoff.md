# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-11-30 → 2026-12-02 — R7: tetto duro del giro di notte indipendente dalla rete, riserve BASSE della fetta 4 bis (sotto-chat di M1), PR #427; riallineata a main il 2-12 dopo il merge della #426 e della #431

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #427 (https://github.com/Gasss23/Gas/pull/427). Numero e URL presi dall'output di `gh api repos/Gasss23/Gas/pulls -X POST` (qui `gh pr` non c'è). L'operatore ha detto «mergia» (riferito da M1 il 30-11); il merge lo fa M1, una PR alla volta. Ramo riallineato a main (merge 00b65ea0, review #903-MERGE-R7 APPROVATO CON RISERVE, solo documenti, corrette nello stesso commit). Revisore del codice #896-R7 APPROVATO.

---

## §1 SCOPE & ESITO FETTE

- **Riserve BASSE di R7 fetta 4 bis (bot #408 V-1/V-2/V-3/V-4, R-867R7-1, cosmetica del nome)**: `FATTA` — 1f75c65 (fetta), 501f327 (test e docstring dopo la #891-R7); revisore #889-R7 → #891-R7 APPROVATO CON RISERVE → #893-R7 APPROVATO.
- **Note di bot e verifica esterna sulla #427 (bot V-1 doppio guasto, bot V-2, verifica esterna V-1)**: `FATTA` — 85feb38; revisore #895-R7 APPROVATO CON RISERVE → #896-R7 APPROVATO.
- **Bot #408 V-3 del 2° giro (compiti già finiti non riportati nell'avviso «INTERROTTO»)**: `SALTATA — dichiarata nella docstring del modulo, non corretta (serve un riepilogo scritto un compito alla volta)`.
- **R7 fetta 5 — piano scritto dal modello (PR #426) e riserve del sottofondo (PR #431)**: `FATTA` in altre PR, mergiate il 2-12 (39bbc0e2, e9c32c50); i loro handoff sono nella storia di main.
- **Merge di origin/main (con la #426 e la #431) nel ramo, 2-12**: `FATTA` — 00b65ea0; conflitti solo nei report, nella memoria e nello stato (regola 3: portati nello stato gli ultimi verdetti del bot sulla #431 e quelli di bot e verifica esterna sulla testa 21124be8); review #903-MERGE-R7 APPROVATO CON RISERVE (riserve di documenti corrette nello stesso commit).

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |  12 ++++++++++
 modules/notte/notte.py             |  91 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++-----------
 reports/diff_sessione.md           |  15 +++++-------
 reports/handoff.md                 | n/d
 reports/stato_progetto.md          |   6 ++---
 reports/ultimo_report.md           |  32 ++++++++++++++------------
 tests/test_unit_notte.py           | 203 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
```

NB: regola «n/d» — il conteggio di `reports/handoff.md` non è misurabile mentre lo si scrive; tolta la riga di totale.

## §3 GIT LOG --ONELINE (sessione)

```
00b65ea0 Merge di origin/main (con le PR #426 e #431 mergiate) nella PR #427
21124be8 docs(fine-task): PR #427 dopo bot e verifica esterna, report, handoff e stato del progetto
85feb382 fix(notte): doppio guasto del tetto duro, traccia col motivo vero, costante dei 60 s provata
04a541b5 chore(revisore): memoria review #896 — APPROVATO
0e6d447d chore(revisore): memoria review #895 — APPROVATO CON RISERVE
7ca63ee6 docs(fine-task): riserve BASSE della R7 fetta 4 bis, report, handoff e stato del progetto (PR #427)
501f3278 test(notte): arresto di sicurezza provato su ordine, scrittura rotta e funzione presa all'armo
d7377a4a chore(revisore): memoria review #893 — APPROVATO
1f75c657 fix(notte): tetto duro del giro indipendente dalla rete, riserve BASSE della R7 fetta 4 bis
944e8f4f chore(revisore): memoria review #891 — APPROVATO CON RISERVE
52bd8978 chore(revisore): memoria review #889 — APPROVATO CON RISERVE
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione. I commit di main entrati col merge 00b65ea0 non sono in questo intervallo (base = merge-base con main).

## §4 VERDETTO DEL REVISORE (per commit motore)

Commit 1f75c65: review #889-R7 (primo giro) e #891-R7 (secondo giro, sul diff committato). Commit 501f327: review #893-R7. Commit 85feb38: review #895-R7 (primo giro) e #896-R7 (secondo giro, sul diff committato). Merge 00b65ea0: review #903-MERGE-R7. Verdetti integrali, incollati (tolta solo l'indentazione del passaggio fra agenti).

### Review #889-R7 (primo giro, diff poi corretto)

## VERDETTO: APPROVATO CON RISERVE

Review #889-R7, fatta solo nel worktree /tmp/claude-0/-home-user-Gas/6b6665e9-5065-5edc-9b16-911004c2f355/scratchpad/notte (ramo claude/r7-notte-riserve, base 4c6b658). Diff staged: 2 file, +189/−13, sha256 7028877f. Ho letto prima CLAUDE.md (sezioni 5, 8, 9), la voce di reports/stato_progetto.md a riga 407 e la memoria (#866-R7 e #867-R7). /home/user/Gas non l'ho toccato.

**Risposta alla tua domanda.** Sì, in teoria il timer di sicurezza può fermare un invio lento che sarebbe riuscito. È accettabile, per tre motivi:
1. Il timer esiste solo dentro `_giro_scaduto`, cioè dopo che il tetto duro ha già deciso di fermare il processo. In un giro normale non viene mai armato.
2. Un invio riuscito ma più lungo di 60 s è quasi impossibile. `_tg_post` ha 15 s di tetto per ogni fase di rete (`INVIO_TIMEOUT_SECS = 15`, modules/telegram/bot.py:349) e non ritenta. Per superare 60 s e riuscire lo stesso servono più fasi vicine al tetto: DNS lento, più IPv6 che non risponde, più TLS e risposta lenti. Gli invii a più ID partono in parallelo (fino a 8 alla volta) e Gas ha 1-2 ID.
3. Se scatta, si perde solo l'avviso «INTERROTTO». L'uscita con codice 1 è la stessa che arriverebbe pochi secondi dopo. `_giro_scaduto` non scrive file, quindi non c'è un rischio nuovo sui dati. Il rischio che il processo si fermi mentre il thread principale scrive c'era già con il primo timer.

**Elementi del diff esaminati**
- modules/notte/notte.py:1048 — il timer di sicurezza viene armato dopo la guardia e prima di log e invio. Rischi esaminati: armato anche a guardia chiusa (no: c'è il return prima), fallimento dell'armo (intercettato e loggato, l'avviso parte lo stesso), ordine rispetto all'invio. Esito: ok.
- modules/notte/notte.py:1060 — nel finally il timer viene tolto e poi parte `_termina_giro`. Rischio esaminato: corsa tra il timer e la fine dell'invio. Se scattano insieme, entrambi chiamano os._exit(1): stesso codice, nessun danno. Esito: ok.
- modules/notte/notte.py:1259 — l'attesa nel finally ora è `join(ATTESA_AVVISO_DURO_S + 30)`. L'attesa parte dopo l'armo del timer di sicurezza, quindi il margine è sempre almeno 30 s. Senza il timer di sicurezza (armo fallito) resta il caso di R-867R7-1, ma è loggato e molto improbabile. Esito: ok.
- modules/notte/notte.py:1211 — `guardia["compito"] = None` dopo il ciclo dei compiti. Esito: ok (cosmetica chiusa).
- modules/notte/notte.py:1022 — la docstring dice che il browser muore col processo. Verificato leggendo il codice: bwrap è lanciato con `--die-with-parent` (modules/web/browser.py:350), e sul Mac il browser è spento (modules/web/browser.py:198). `claude -p` invece ha una sessione propria (brains/claude_cli.py:428). Esito: ok.
- modules/notte/notte.py:50 — la docstring del modulo: tetto del compito morbido, tetto del giro duro, limiti dichiarati. La frase «di quei compiti restano le righe di metadati nel diario» è vera (modules/notte/notte.py:358). Esito: riserva, vedi R-889R7-2.
- tests/test_unit_notte.py:2971 — test con timer veri da 0,05 s. Verifica che il processo si ferma mentre l'invio è ancora appeso. Il thread non resta appeso dopo il test. Esito: ok.
- tests/test_unit_notte.py:3018, tests/test_unit_notte.py:3040, tests/test_unit_notte.py:3070, tests/test_unit_notte.py:3096 — attesa più lunga del timer di sicurezza, scatto dopo l'ultimo compito, nome del compito messo dal giro, os._exit(1) davvero chiamato. Ho controllato anche che il secondo armo dentro `_giro_scaduto` non rompa i test vecchi che sostituiscono `_TettoGiro`: tests/test_unit_notte.py:2928 ri-arma il timer al secondo giro, quindi il test resta valido. Esito: ok.

**Verifiche mie**
- 244 passed con il venv dello scratchpad. Nell'albero non ci sono modifiche fuori dall'indice, quindi i test girano sul codice staged.
- 4 mutanti miei, tutti presi dai test: join(60); timer di sicurezza a MARGINE_DURO_S; timer di sicurezza che non ferma; os._exit(0).
- Sonda reale in un processo separato, con l'invio appeso dentro un `recv` (rilascia il GIL come `getaddrinfo` sul DNS), codice staged contro la base:
  - compito appeso: rc 1 in 4 s; sulla base il processo era ancora appeso dopo 100 s (V-2 chiusa).
  - compito che finisce dopo lo scatto del timer: rc 1 in 3 s; sulla base ritorno normale rc 0 dopo 64 s, senza avviso. È R-867R7-1 riprodotta sulla base e chiusa qui.
- Script delle sonde: /tmp/claude-0/-home-user-Gas/6b6665e9-5065-5edc-9b16-911004c2f355/scratchpad/sonda889/sonda.py e /tmp/claude-0/-home-user-Gas/6b6665e9-5065-5edc-9b16-911004c2f355/scratchpad/sonda889/finestra.py
- Nessun taglio della cronologia, nessun output di tool simulato. Le eccezioni sono intercettate.

**Riserve**
- **R-889R7-1 BASSA** — Quando il timer di sicurezza ferma il processo, non lascia traccia: in gas_debug.log l'ultima riga è «tetto di tempo duro … (compito in corso: X)», e «inviato» o «non inviato» non compaiono. Se aggiungete la traccia, NON usate logging: il lock del gestore del log può tenerlo il thread appeso, e il timer di sicurezza resterebbe bloccato. Usate `os.write(2, b"...")` dentro un try, poi `_termina_giro()`. In alternativa dichiaratelo come limite.
- **R-889R7-2 COSMETICA** — Docstring a modules/notte/notte.py:59: con lo scatto dopo l'ultimo compito «il riepilogo normale si perde» vale per Telegram. ultimo_giro.md invece dipende da una corsa tra i due thread: con un invio di 1 s non viene scritto, con 4 s sì (sonda finestra.py). Proposta: «si perde il riepilogo su Telegram; ultimo_giro.md si scrive solo se il giro ci arriva prima dell'arresto».
- **R-889R7-3 COSMETICA, preesistente** — I due timer non scattano mentre codice C tiene il GIL (il lock che lascia girare un solo thread Python alla volta). Prova: una regex catastrofica ha fatto scattare un Timer da 0,5 s solo a 5,7 s (Python 3.13). Nel giro non conosco percorsi del genere: le regex del filtro dei contatti sono letterali escapati (gas.py:265) e grep gira in un sottoprocesso. Però la docstring dice «anche se un compito è appeso dentro una chiamata» senza questo limite. Proposta: «vale per le attese che rilasciano il GIL (rete, sottoprocessi)».

**Promemoria di processo (non è un finding)**: la voce «R7 fetta 4 bis» in reports/stato_progetto.md:407 va aggiornata prima del fine-task:
- R-867R7-1 e la cosmetica del nome sono chiuse;
- V-1, V-2, V-3 e V-4 del bot #408 sono chiuse;
- V-3 del 2° giro è dichiarata, non corretta;
- vanno aggiunte R-889R7-1, -2 e -3.

**Rischi esclusi**
- Lo scatto vero di bwrap `--die-with-parent` non l'ho provato: bwrap qui non è installato. L'ho verificato solo leggendo il codice e la documentazione di bwrap.
- Il comportamento sul Mac sotto launchd e un DNS appeso vero non li ho riprodotti: l'appeso l'ho simulato con un `recv` che rilascia il GIL come `getaddrinfo`.
- Non ho misurato quanto dura un invio Telegram nella rete del Mac.

**Memoria**: riga contatore #889-R7 e 2 lezioni aggiunte a /tmp/claude-0/-home-user-Gas/6b6665e9-5065-5edc-9b16-911004c2f355/scratchpad/notte/.claude/agents/memoria_revisore.md. Committate solo nel worktree (commit 52bd897 sul ramo claude/r7-notte-riserve, lanciato con CLAUDE_PROJECT_DIR puntato al worktree). Le lezioni:
- un timer di controllo dentro lo stesso processo non ferma codice C che tiene il GIL;
- il timer di sicurezza non deve usare lock condivisi come quello del logging.

Lo staging dei due file in review è intatto (sha256 del diff ancora 7028877f). Il marcatore della review (`segna_review_ok`) va creato da te.

### Review #891-R7 (secondo giro, diff committato in 1f75c65)

## VERDETTO: APPROVATO CON RISERVE

Review #891-R7, secondo giro dopo la #889-R7. Ho revisionato il diff staged del worktree `/tmp/claude-0/-home-user-Gas/6b6665e9-5065-5edc-9b16-911004c2f355/scratchpad/notte`, ramo claude/r7-notte-riserve: 2 file, +211/−13, sha256 del diff c7e0f1b6, invariato dopo il mio commit. Prima ho letto CLAUDE.md §5, la voce «R7 fetta 4 bis» di reports/stato_progetto.md e la memoria del worktree. Nel diff non c'è slicing della history né output di tool simulato, e i guardrail (10 iterazioni, 8k, `_get_window`) non sono toccati.

**Elementi esaminati**
- modules/notte/notte.py:1033 — `_arresto_di_sicurezza`: scrive una riga con `os.write(2, …)` dentro try, poi chiama `termina()`. Rischio esaminato: lock condivisi e stderr non scrivibile. Ho provato quattro casi reali, ognuno in un processo separato. (a) Avviso appeso in recv: rc 1 in 3 s e riga presente sullo stderr. (b) Avviso appeso con il lock del gestore del log preso dal thread appeso: rc 1 in 3 s e riga presente, quindi «niente logging» è provato. (c) Stderr chiuso con `2>&-`: rc 1 in 3 s. (d) Timer già partito e fine normale del giro: rc 1 in 3 s. — ok, R-889R7-1 chiusa.
- modules/notte/notte.py:1064 — `termina = _termina_giro` viene catturata all'armo e la lambda la chiama alla riga 1066. Rischio esaminato: un timer che scatta dopo che il test ha tolto il monkeypatch chiamerebbe il vero `os._exit`. In produzione la variabile globale non cambia mai, quindi è solo igiene dei test. — ok, ma vedi R-891R7-2.
- modules/notte/notte.py:1081 — `sicurezza.cancel()` nel finally, dentro try. Rischio esaminato: eccezione nella cancellazione (§9). — ok.
- modules/notte/notte.py:1277 — `tetto_duro.join(ATTESA_AVVISO_DURO_S + 30)`: l'attesa supera quella del timer di sicurezza, così il processo lo chiude sempre un timer. La sonda (d) lo conferma. — ok.
- modules/notte/notte.py:53 e modules/notte/notte.py:64 — docstring del modulo. Il tetto duro vale per le chiamate che rilasciano il GIL; codice C che lo tiene ritarda i timer. Dopo l'ultimo compito si perde il riepilogo su Telegram e ultimo_giro.md si scrive solo se il giro ci arriva prima dell'arresto. Rischio esaminato: affermazioni non vere. Corrispondono alle sonde della #889. — ok, R-889R7-2 e R-889R7-3 chiuse.
- modules/notte/notte.py:1028 — affermazione nuova: «il browser muore col processo». L'ho verificata nel contesto: modules/web/browser.py:350 (`bwrap --die-with-parent`) e modules/web/browser.py:198 (il browser è acceso solo su Linux; sul Mac è spento). — ok.
- tests/test_unit_notte.py:2971 — test col timer vero e capfd. Uccide i mutanti «os.write tolto», «sicurezza che non ferma» e «riga scritta sul fd 1». Non è instabile: nel codice la scrittura precede `termina`, quindi quando `fermato` è acceso la riga c'è già. — ok.
- tests/test_unit_notte.py:3012 — `t.fn()` con il commento «ferma con la funzione presa all'armo». Rischio esaminato: il test prova davvero la closure? No: il mutante con lookup globale (`_arresto_di_sicurezza(_termina_giro)`) passa 244 su 244. — riserva R-891R7-2.

**Verifiche**
- tests/test_unit_notte.py: 244 passed.
- 6 mutanti su una copia separata (`/tmp/claude-0/-home-user-Gas/6b6665e9-5065-5edc-9b16-911004c2f355/scratchpad/mut891`): 3 uccisi, 3 sopravvissuti (try tolto attorno a os.write, termina prima di os.write, closure → lookup globale). Il worktree non è stato modificato (cmp ok).
- Caratteri invisibili (Cf) nei 2 file: 0.

**Riserve**
- R-891R7-1 BASSA — Due proprietà dell'arresto di sicurezza non hanno un test.
  - Se togli il try attorno a os.write, la suite passa ancora. Ma una scrittura che solleva (EBADF, ENOSPC con disco pieno) ucciderebbe il thread del timer senza arresto: il processo resterebbe appeso, cioè proprio il caso V-2.
  - Anche l'ordine «riga, poi uscita» non è testato. In produzione, uscire prima di scrivere significa nessuna traccia.
  - Oggi il codice è giusto (sonda c), manca il test di regressione. Correzione: un test diretto su `_arresto_di_sicurezza` con `notte.os.write` finto. Prima versione: os.write solleva OSError e si verifica che termina venga chiamata. Seconda versione: os.write registra «write», termina registra «fermo», e si verifica l'ordine ["write", "fermo"].
- R-891R7-2 COSMETICA — tests/test_unit_notte.py:3012 dice di provare «la funzione presa all'armo» ma non cambia `_termina_giro` prima di `t.fn()`, quindi closure e lookup globale passano uguali. Basta ri-patchare `_termina_giro` dopo l'armo e verificare che venga chiamata la prima funzione, oppure togliere la frase.
- R-891R7-3 COSMETICA — La docstring a modules/notte/notte.py:1035 dice «stderr (launchd.log)». Per il giro lanciato da Telegram la riga va in .gas_notte/telegram_giro.log (modules/telegram/bot.py:744, stderr=STDOUT sul file).

**Rischi esclusi (non verificati)**
- Comportamento sul Mac con launchd vero: non riproducibile qui. Lo stderr va su file (scripts/notte/com.gas.notte.plist:27), quindi os.write non si blocca. Non ho provato un terminale fermato con XOFF.
- Il caso di fd 2 chiuso all'avvio e poi riusato da un file aperto dopo: la riga finirebbe in quel file. È solo teorico, perché launchd e il bot danno sempre uno stderr valido.
- Suite kernel: tests/test_unit_kernel.py non importa modules.notte. L'ho lanciata con pytest, che non è il modo usato dalla CI (`python tests/test_unit_kernel.py`): T93a fallisce per i gestori di log di pytest, cosa che non c'entra col diff. Non l'ho rilanciata in modo canonico.

**Memoria**
Riga #891-R7 e 2 lezioni aggiunte in coda alla memoria del worktree, `/tmp/claude-0/-home-user-Gas/6b6665e9-5065-5edc-9b16-911004c2f355/scratchpad/notte/.claude/agents/memoria_revisore.md`. Committata da sola nel worktree: 944e8f4, «chore(revisore): memoria review #891 — APPROVATO CON RISERVE». Lo staging del diff è intatto.

In /home/user/Gas non ho toccato niente. Il file modificato che si vede lì (modules/sottofondo/__init__.py) non è mio.

Sonde: `/tmp/claude-0/-home-user-Gas/6b6665e9-5065-5edc-9b16-911004c2f355/scratchpad/sonda891/lock.py`, `/tmp/claude-0/-home-user-Gas/6b6665e9-5065-5edc-9b16-911004c2f355/scratchpad/sonda889/sonda.py` e lo script dei mutanti `/tmp/claude-0/-home-user-Gas/6b6665e9-5065-5edc-9b16-911004c2f355/scratchpad/mut891_run.py`.

### Review #893-R7 (commit 501f327)

## VERDETTO: APPROVATO

Review #893-R7, fatta solo nel worktree /tmp/claude-0/-home-user-Gas/6b6665e9-5065-5edc-9b16-911004c2f355/scratchpad/notte (ramo claude/r7-notte-riserve). Ho esaminato il diff STAGED: 2 file, +25/−3, sha256 di `git diff --cached` 6dca4975. /home/user/Gas non l'ho toccata.

Prima della review ho letto CLAUDE.md §5, la parte R7 di reports/stato_progetto.md e la memoria del revisore del worktree.

**Elementi del diff esaminati**
- `modules/notte/notte.py:1034`: è la docstring di `_arresto_di_sicurezza` (R-891R7-3). Il rischio era che indicasse un posto sbagliato per la riga di traccia. L'ho controllata con due file di contesto:
  - `scripts/notte/com.gas.notte.plist:27`: per il giro lanciato dal timer, StandardErrorPath è .gas_notte/launchd.log.
  - `modules/telegram/bot.py:742`: per il giro lanciato dal bot, Popen ha stderr=STDOUT dentro .gas_notte/telegram_giro.log.
  - Esito: ok. Anche «l'uscita avviene anche se la scrittura fallisce» corrisponde al codice: os.write sta nel try e `termina()` viene dopo.
- `tests/test_unit_notte.py:3121`: test diretto con `notte.os.write` finto (R-891R7-1). Il rischio era che non distinguesse l'ordine traccia→uscita né la scrittura rotta. Il primo caso controlla `[("write", 2), "fermo"]`, il secondo un OSError(28) seguito da `["fermo"]`. Esito: ok. Uccide i mutanti «termina prima» (con e senza try), «try tolto», «termina dentro il try», «fd 1» e «niente termina». Nota senza peso: `notte.os` è il modulo os, quindi la patch vale per tutto il processo, ma solo per la durata di un test sincrono, che monkeypatch poi annulla. Va bene.
- `tests/test_unit_notte.py:3014`: dopo l'armo e prima di `t.fn()`, `_termina_giro` viene ri-patchata con «altra» (R-891R7-2). Il rischio era che il test non distinguesse la closure dal lookup globale. Esito: ok. Il mutante `lambda: _arresto_di_sicurezza(_termina_giro)` ora fa fallire proprio `test_r7f4b_timer_di_sicurezza_armato_prima_e_tolto_dopo_l_avviso`. Alla riga successiva la ri-patch con «fermo» rimette a posto la funzione per il caso §9, così l'asserzione `["avviso", "fermo"]` resta valida.
- `modules/notte/notte.py:1065` (contesto, non toccato): `termina = _termina_giro` viene preso all'armo, quindi la closure che il test ora prova esiste davvero. Esito: ok.

**Verifiche eseguite**
1. tests/test_unit_notte.py con il venv dello scratchpad: 245 passed.
2. 8 mutanti miei su `_arresto_di_sicurezza` e sulla lambda di armo, con lo script /tmp/claude-0/-home-user-Gas/6b6665e9-5065-5edc-9b16-911004c2f355/scratchpad/mut893/run.py. Il file originale è stato ripristinato e verificato con cmp. Risultato: 7 uccisi. Sopravvive solo `except OSError` al posto di `except Exception`, che in pratica è equivalente: encode di una costante non solleva e os.write solleva solo OSError.
3. Nel diff: 0 caratteri invisibili, `git diff --cached --check` pulito.
4. Il §5 non è toccato: niente history, niente simulazione dei tool. La modifica al motore è solo una docstring, senza cambi di comportamento.

**Finding**: nessuno. R-891R7-1, R-891R7-2 e R-891R7-3 sono chiuse.

**Rischio escluso**: la suite completa (tests/) non ho potuto farla girare. Tenta connessioni di rete verso Hugging Face, che il proxy rifiuta (403), e l'ho fermata. Il diff tocca solo una docstring del motore e un file di test, quindi il rischio è minimo, ma resta non verificato. Non ho rifatto nemmeno la sonda in processo separato del #891 (stderr reale e lock del log): il comportamento del codice non è cambiato.

**Memoria**: ho aggiunto la riga contatore `#893-R7 — 2026-11-30 — APPROVATO — …` (nessuna lezione nuova) in /tmp/claude-0/-home-user-Gas/6b6665e9-5065-5edc-9b16-911004c2f355/scratchpad/notte/.claude/agents/memoria_revisore.md. L'ho committata con scripts/commit_memoria_revisore.sh: commit d7377a4a, che contiene solo quel file. HEAD del worktree passa quindi da 1f75c65 a d7377a4a, mentre lo staging del diff sotto review (2 file, +25/−3) resta intatto.


### Review #895-R7 (note di bot e verifica esterna sulla #427, primo giro, diff poi corretto)

## VERDETTO: APPROVATO CON RISERVE

Review #895-R7. L'ho fatta solo nel worktree `/tmp/claude-0/-home-user-Gas/6b6665e9-5065-5edc-9b16-911004c2f355/scratchpad/notte`, sul ramo claude/r7-notte-riserve: diff staged di 2 file, +45/−7, sha256 2ff40600…. Prima ho letto CLAUDE.md (identico a quello del principale; sezione 5), reports/stato_progetto.md (solo le parti che servivano) e .claude/agents/memoria_revisore.md, la copia di quella cartella.

Le tre note sono chiuse. Restano una riserva BASSA (un test manca) e due COSMETICHE. Nel diff non c'è slicing della history, non c'è simulazione di tool e non ci sono caratteri invisibili. Il tetto di 10 iterazioni, il tetto di output e `_get_window` non vengono toccati.

**Elementi esaminati**
- `modules/notte/notte.py:1281`: dopo `tetto_duro.join(ATTESA_AVVISO_DURO_S + 30)`, se il timer del tetto è ancora vivo, si chiama `_arresto_di_sicurezza(_termina_giro)`. Rischi esaminati:
  - un ritorno normale col giro scaduto;
  - un oggetto senza `is_alive`;
  - un'eccezione dentro il `finally`.
  Il ramo scatta solo con `gia_scaduto` vero. Il `try/except` lo racchiude e `os._exit` libera il lock flock. In produzione `threading.Timer` ha sempre `is_alive`. Se il thread è finito, il processo è già stato fermato da `_termina_giro`. Esito: ok, bot V-1 chiusa.
- `modules/notte/notte.py:1033`: `_arresto_di_sicurezza(termina, scrivi=os.write)`. Rischio esaminato: il default viene preso alla definizione, quindi patchare os.write non lo cambia più. Il test con timer veri e capfd (`tests/test_unit_notte.py:2971`) vede ancora la riga sul fd 2 e passa. Non ci sono altri chiamanti fuori dal modulo (grep). Esito: ok, bot V-2 chiusa.
- `tests/test_unit_notte.py:3138`: il test blocca `ATTESA_AVVISO_DURO_S == 60` e la frase «ATTESA_AVVISO_DURO_S (60 s» della docstring (`modules/notte/notte.py:56`). Esito: ok, verifica esterna V-1 chiusa. Ho ucciso sia il mutante con la costante a 600 sia quello con la docstring a «90 s».
- `tests/test_unit_notte.py:3145`: test parametrico vivo/non vivo. Esito: riserva (R-895R7-1).

**Prove**
- tests/test_unit_notte.py: 248 passed, con il venv dello scratchpad. Il python di sistema non ha openai.
- Mutanti, su una copia dell'indice in `/tmp/claude-0/-home-user-Gas/6b6665e9-5065-5edc-9b16-911004c2f355/scratchpad/mut895`: 6 uccisi su 8. Uccisi: arresto sempre, arresto mai, `is_alive` non chiamata, `scrivi` ignorato, costante a 600, docstring a «90 s». Ne sopravvivono due:
  - M1: `is_alive` controllato PRIMA del join;
  - M4: `_termina_giro()` diretto, senza la riga sullo stderr.

**Finding**
- **R-895R7-1 BASSA**: il test a `tests/test_unit_notte.py:3145` non fissa l'ordine join → is_alive, e con il join finto che non aspetta il mutante M1 passa. In produzione M1 fermerebbe il processo mentre il timer sta ancora mandando l'avviso «INTERROTTO»: si perderebbe l'avviso, cioè proprio quello che R-866R7-2 e R-867R7-1 proteggono. Correzione provata nella copia: `passi = []`, `t.join = lambda s=None: passi.append("join")`, `t.is_alive = lambda: passi.append("vivo") or vivo` e `assert passi == ["join", "vivo"]`. Con questo test M1 muore (2 failed).
- **R-895R7-2 COSMETICA**: nel doppio guasto la riga sullo stderr è `ARRESTO_AVVISO_APPESO` (`modules/notte/notte.py:138`), cioè «processo fermato dal timer di sicurezza». In questo caso però ferma la fine del giro, e il timer di sicurezza non era armato. Nessun test guarda la riga su questo ramo (M4 sopravvive). Basta un capfd sul caso vivo=True, eventualmente con un testo distinto.
- **R-895R7-3 COSMETICA**: la docstring del modulo (`modules/notte/notte.py:50`-70) non descrive il nuovo ramo. Non dichiara neanche il limite che resta: compito ancora appeso, timer di sicurezza non armato e avviso appeso insieme lasciano il processo appeso, perché il giro non arriva mai al `finally`. Serve un fallimento nella creazione del thread, quindi è un caso raro. Inoltre `monkeypatch` non è più usato in `tests/test_unit_notte.py:3121`.

**Rischio escluso**
- Non ho rifatto la sonda in un processo separato, con thread reali e invio appeso, sul ramo del doppio guasto: per ottenerlo bisogna far fallire l'armo del timer di sicurezza dentro un processo vero. Mi sono fermato a unit test e mutanti. Le sonde reali delle review #889/#891 riguardavano gli altri rami.
- Non ho verificato il comportamento su launchd o sul Mac: non è riproducibile qui.
- Non ho eseguito la suite del kernel: il diff non tocca gas.py.

**Memoria**
- Nella memoria del worktree ho aggiunto la riga `#895-R7 — 2026-11-30 — APPROVATO CON RISERVE — …`, più una lezione: un controllo «dopo l'attesa» va testato sull'ordine, perché un join finto che non aspetta nasconde l'inversione.
- L'ho committata con `scripts/commit_memoria_revisore.sh` (commit 0e6d447d), dentro il worktree, passando `CLAUDE_PROJECT_DIR` sul worktree. HEAD ora è 0e6d447d invece di 7ca63ee6; il diff staged è intatto (stesso sha256 2ff40600…), quindi il marcatore si può generare sul diff revisionato.
- Non ho toccato /home/user/Gas: lì ho solo letto l'hook del gate. Un mio comando di sola lettura è stato bloccato dall'hook del gate perché il testo conteneva la parola «commit»; l'ho rilanciato separato, senza effetti.

### Review #896-R7 (secondo giro, diff committato in 85feb38)

## VERDETTO: APPROVATO

Review #896-R7, quinto giro sulle riserve della R7 fetta 4 bis. Ramo claude/r7-notte-riserve, PR #427, nel worktree /tmp/claude-0/-home-user-Gas/6b6665e9-5065-5edc-9b16-911004c2f355/scratchpad/notte. Ho guardato il diff staged sopra 0e6d447d: 2 file, +57/−9, sha256 del diff d03bbeb8, uguale prima e dopo il commit di memoria. Prima della review ho letto CLAUDE.md §5, le parti R7 di reports/stato_progetto.md e la memoria del worktree.

**Elementi del diff esaminati**
- `modules/notte/notte.py:1287` — dopo `tetto_duro.join(ATTESA_AVVISO_DURO_S + 30)` controlla `is_alive`. Se il timer del tetto è ancora vivo, `modules/notte/notte.py:1292` chiama `_arresto_di_sicurezza(_termina_giro, motivo=ARRESTO_FINE_GIRO)`.
  - Rischio esaminato: ordine dei passi, ritorno normale con il giro scaduto, crash nel finally.
  - La chiamata sta dentro try/except (§9) e `_termina_giro` viene cercata al momento della chiamata, quindi i test possono sostituirla.
  - Con il timer di sicurezza armato, quello scatta a 60 s, prima che finisca l'attesa di 90 s. Se lo ritarda il GIL tenuto da codice C (limite già dichiarato), il ramo nuovo ferma comunque con rc 1.
  - Esito: ok.
- `modules/notte/notte.py:143` e `modules/notte/notte.py:1038` — nuovo testo `ARRESTO_FINE_GIRO` e parametro `motivo`. Il default resta `ARRESTO_AVVISO_APPESO`, quindi il timer di sicurezza a `modules/notte/notte.py:1075` scrive la stessa riga di prima. La firma è compatibile all'indietro: gli unici chiamanti sono le due righe del modulo. Esito: ok. **R-895R7-2 chiusa.**
- `tests/test_unit_notte.py:3167` — `passi == ["join", "vivo"]`: `join` e `is_alive` finti registrano l'ordine. Il controllo con capfd su `ARRESTO_FINE_GIRO` vale solo nel caso vivo=True. Esito: ok. **R-895R7-1 chiusa.**
- `modules/notte/notte.py:57` — la docstring del modulo descrive il ramo nuovo e dichiara il limite dei tre guasti insieme. `tests/test_unit_notte.py:3121` non usa più `monkeypatch`. Esito: ok. **R-895R7-3 chiusa.**
  - Nota cosmetica: la riga 60 della docstring è lunga 114 caratteri, le altre restano sotto 85.

**Verifiche fatte**
- **Test:** tests/test_unit_notte.py dà 248 passed.
- **Mutanti** (su una copia dei file): 10 su 10 uccisi.
  - `is_alive` controllato prima del `join` (era sopravvissuto nella #895).
  - `_termina_giro` chiamata direttamente (era sopravvissuto nella #895).
  - `motivo` omesso.
  - `motivo` ignorato nella riga scritta.
  - Default di `motivo` scambiato.
  - Scrittura sul fd 1 invece del fd 2.
  - Arresto mai o sempre.
  - `is_alive` non chiamata.
  - `join(1)`.
- **Prova in un processo separato.** Condizioni: secondo armo che solleva (timer di sicurezza non armato), avviso appeso in `recv`, compito che finisce dopo lo scatto del tetto.
  - Con il fix il processo esce con rc 1 in circa 7 s e sullo stderr compare «notte: giro scaduto e avviso del tetto duro ancora appeso: processo fermato a fine giro».
  - Sul codice di HEAD 0e6d447d il giro torna normale con rc 0 («RITORNO NORMALE 0»): il problema segnalato dal bot (bot #427 V-1) si riproduce, e con il fix è chiuso.
- **Tre guasti insieme** (anche il compito appeso): il processo resta appeso sia su HEAD sia col fix (fermato dal timeout, rc 124), come dice la docstring.
- **Altri controlli:** nel diff 0 caratteri invisibili. Nessun taglio diretto della history e nessuna simulazione di output dei tool: il kernel finto è un doppio di test.

**Note cosmetiche (non sono riserve, non serve tracciarle)**
- R-896R7-1 COSMETICA: `modules/notte/notte.py:60` è lunga 114 caratteri e rompe l'a capo della docstring.
- R-896R7-2 COSMETICA: la docstring del test a `tests/test_unit_notte.py:3145` dice «timer di sicurezza non armato». In realtà il finto `_TettoGiro.arma` accetta anche il secondo armo, e il guasto è simulato solo da `is_alive`. Il caso reale lo copre la mia prova in processo separato, non il test.

**Rischi esclusi (non verificati)**
- Comportamento reale sul Mac (launchd, riga nel log di launchd o in `.gas_notte/telegram_giro.log`): qui non si può riprodurre.
- Rete Telegram vera: nella prova l'avviso era sostituito da un `recv` appeso.
- Runner del kernel (`tests/test_unit_kernel.py`) non completato in modo valido. Lanciato sotto pytest dà 1209 PASS e 1 FAIL (T93a), che però è un effetto dei gestori di log di pytest. Lanciato come in CI si blocca a T30, mentre scarica il modello di embedding, e l'ho fermato. Il diff tocca solo modules/notte/notte.py e il suo test, quindi la CI resta il controllo di riferimento.

**Memoria**
- Riga contatore #896-R7 aggiunta in /tmp/claude-0/-home-user-Gas/6b6665e9-5065-5edc-9b16-911004c2f355/scratchpad/notte/.claude/agents/memoria_revisore.md.
- Committata da sola nel worktree (04a541b5) con `scripts/commit_memoria_revisore.sh`, con CLAUDE_PROJECT_DIR puntato al worktree. L'index resta quello di prima: il diff staged è ancora d03bbeb8.
- Nessuna lezione nuova: quella sui limiti dichiarati da provare c'è già.
- /home/user/Gas non l'ho toccato.

Le prove sono in /tmp/claude-0/-home-user-Gas/6b6665e9-5065-5edc-9b16-911004c2f355/scratchpad/sonda896/ (doppio.py, out_*.txt, err_*.txt); lo script dei mutanti è /tmp/claude-0/-home-user-Gas/6b6665e9-5065-5edc-9b16-911004c2f355/scratchpad/mut896_run.py.

### Review #903-MERGE-R7 (merge di origin/main e9c32c50, dopo il merge della #431)

## VERDETTO: APPROVATO CON RISERVE

Review #903-MERGE-R7 (sotto-chat R7 di M1). Oggetto: il merge in corso, non ancora committato, di origin/main e9c32c50 nel ramo `claude/r7-notte-riserve` (PR #427). HEAD 21124be8, merge-base 4c6b6589. Il diff in stage rispetto a HEAD ha 45 file, +5964/−270; lo sha256 del diff staged era 8968cab8… prima della mia riga di memoria. Contro main restano 7 file. Prima della review ho letto CLAUDE.md (§5, §8, §9), la regola 3 di `reports/lavoro_parallelo.md`, lo stato (righe 4 e 400–416) e la mia memoria, in particolare le lezioni #899, #901 e #902 sulla regola 3.

**Integrità meccanica**
- `git ls-files -u` è vuoto e `--check` è pulito. Non ci sono marcatori di conflitto, né caratteri Cf/Cc o CR nelle 527 righe aggiunte rispetto a main. Il working tree coincide con l'indice (a parte la mia riga di memoria).
- I 43 file toccati solo da main sono identici, blob per blob, a MERGE_HEAD.
- `modules/notte/notte.py` e `tests/test_unit_notte.py` sono identici a HEAD. **Non c'è stata nessuna unione automatica**: main non li tocca tra 4c6b6589 ed e9c32c50, quindi `git merge-file` non serve.
- handoff, ultimo_report e diff_sessione sono la versione di HEAD; la bacheca è quella di main.
- Memoria: l'indice è uguale a main più le 10 righe del ramo (#889-R7 … #896-R7) messe subito prima di #899-MERGE-R7. Confronto esatto: nessuna riga persa né estranea.

**Citazioni**
- `modules/notte/notte.py:1096` — `esegui_notte`, che main chiama da gas.py:7490. Rischio esaminato: firma o nome cambiati dal ramo, che romperebbero il chiamante portato da main. Esito: **ok**, il ramo aggiunge soltanto (`_arresto_di_sicurezza`, `ATTESA_AVVISO_DURO_S`, `ARRESTO_*`) e non toglie nulla. Anche `riflessione_auto_attiva` (`modules/notte/notte.py:279`, chiamata da main in `modules/telegram/bot.py:890` e gas.py:7465), `AVVIO` e `NOTTE_DIR` sono presenti.
- `modules/notte/notte.py:701` — importa `TELEGRAM_MAX_CHARS`, `invia_notifica` e `lunghezza_telegram` da `modules/telegram/bot.py`, che main ha cambiato (+71 righe: comandi solo dal mittente, conferme dell'annullo). Rischio: un nome sparito o spostato. Esito: **ok**, i tre nomi sono a `modules/telegram/bot.py:46`, `modules/telegram/bot.py:219` e `modules/telegram/bot.py:413`. Anche `STATI_CHIUSI`, `approval_timeout_notte_secs` e `default_db_path` sono in `modules/memory/store.py` (main ha cambiato store.py solo aggiungendo righe).
- `modules/notte/notte.py:1042` — la docstring dice che la riga sullo stderr va in `.gas_notte/telegram_giro.log` per il giro lanciato da Telegram. Rischio: main ha cambiato il lancio. Esito: **ok**, `modules/telegram/bot.py:744` ha ancora `stderr=subprocess.STDOUT`, alla stessa riga della base.
- `tests/test_unit_notte.py:21` — il test importa `modules.telegram.bot` e `gas`, tutti e due cambiati da main. Rischio: interazione rotta tra il codice nuovo di main e la suite del ramo. Esito: **ok**, la suite gira sull'albero unito: **248 passed** in 4,7 s col venv dello scratchpad.
- `reports/stato_progetto.md:413` (contesto, R7 fetta 5) — è main con, in più, la #431 mergiata e gli ultimi verdetti del bot. Controllati via API: la #431 è chiusa e mergiata il 2026-12-02 alle 02:06Z con merge commit e9c32c50, testa e523d0c1.
  - Ultima review del bot su e523d0c1: APPROVATO CON RISERVE, V-1 BASSA (il margine del 10% non è legato al costo del piano) e V-2 COSMETICA (nessun test di `_forte_senza_conto`). Corrisponde al testo.
  - Review su 5b750f67 (verifica annullata): V-1 MEDIA (handoff-check rosso), chiusa su e523d0c1 dove handoff-check è pass; V-2 BASSA, uguale alla V-1 successiva. Corrisponde.
  - L'unico commento di verifica esterna sulla #431 è su 91b6b3fa e il suo contenuto è già nella riga (R-902MR7-1).
  - Il §7 dell'handoff di main (R-898R7-2, R-897R7-3, R-898R7-1, R-894R7-2, R-888R7-4/5, bot 91b6b3fa V-1, ve #431 V-2, `segna_passo`) è tutto nella riga.
  - Esito: **riserva R-903MR7-1**.
- `reports/stato_progetto.md:414` (contesto, R7 fetta 4 bis) — è la riga del ramo più lo stato del merge e i verdetti sulla testa 21124be8. Controllati via API:
  - bot su 21124be8: V-1 BASSA (unit-suite non finita; poi conclusa success alle 14:43:05Z) e V-2 COSMETICA (descrizione della PR);
  - il corpo attuale della PR dice «238 → 248 passed» e cita #895-R7/#896-R7 e bot #427 V-1/V-2, quindi la correzione segnalata dalla tua nota è vera;
  - la verifica esterna su 21124be8 ha V-1 BASSA (tre guasti), V-2 COSMETICA (R-896R7-1/2) e V-3 COSMETICA (CI non finita).
  - Esito: **ok**, con la riserva R-903MR7-2.
- `reports/stato_progetto.md:4` — la voce del ramo, datata 2-12, sta in testa a quelle di main, la più nuova per prima. Le righe 400–401 («Mani alla voce», «Voce italiano») sono uguali a main; la frase del ramo su ve #414 V-4 è già in main. Esito: **ok**.

**Riserve**
- **R-903MR7-1 BASSA-doc** — In `reports/stato_progetto.md:413` il bot #426 V-1 compare ancora come chiuso in due punti: nella lista «Chiuse nella PR #431 …: bot #426 V-1 BASSA (niente piano con meno del 10%…)» e in «su ed6a6255 V-1 BASSA (…: chiusa nella #431 col margine del 10%)». La frase aggiunta ora dice invece «è una mitigazione, non una chiusura del bot #426 V-1». La riga si contraddice da sola; è lo stesso schema della lezione #901 (stesso id, significato diverso). Correzione: in tutti e due i punti scrivere «mitigata nella #431 (resta aperta come bot #431 V-1 su e523d0c1)».
- **R-903MR7-2 COSMETICA** — Due cose:
  - in `reports/stato_progetto.md:414` «riallineata a main il 2-12» non ha il numero della review del merge (la riga 413 lo mette: «review #899-MERGE-R7 e #901-MERGE-R7»); aggiungere «review #903-MERGE-R7»;
  - il corpo della PR #427 dice ancora «Lavoro della notte: **non mergiare**, decide l'operatore», mentre lo stato ora dice che l'operatore ha detto «mergia». Allinearli nel fine-task.
- Nota, non riserva: nella memoria il blocco R7 non è in stretto ordine di numero (#888…#898, poi #889…#896). È la stessa scelta accettata in #902-MERGE-R7 (gruppi per fetta, tutti del 30-11).

**Guardrail**: il merge non tocca `_get_window`, il tetto di 10 iterazioni, il tetto di 8k sull'output né la regola «solo il forte». Nel codice del ramo non c'è slicing della storia né simulazione di output dei tool.

**Rischi esclusi (cosa NON ho verificato)**
- Che l'operatore abbia detto «mergia» per la #427 (via M1, 30-11), scritto in `reports/stato_progetto.md:414`. Non è in nessun file del repo (né di main né del ramo) e in nessun commento della PR; l'handoff di main lo dice solo per la #431. È un'affermazione riferita da M1, che non posso provare da qui.
- Le altre suite e la suite del kernel sull'albero unito: le stai girando tu. Io ho rilanciato solo `tests/test_unit_notte.py`; la ve #427 aveva già notato che il diff del ramo non tocca gas.py.
- Il comportamento reale sul Mac (launchd, stderr su file, Telegram vero): non riproducibile qui.

**Memoria**: aggiunte nel working tree di `/tmp/claude-0/-home-user-Gas/6b6665e9-5065-5edc-9b16-911004c2f355/scratchpad/notte/.claude/agents/memoria_revisore.md`, non committate (merge in corso), due righe da mettere in stage tu prima del marcatore:
1. la riga contatore `#903-MERGE-R7 — 2026-12-02 — APPROVATO CON RISERVE — …`;
2. una lezione: quando un verdetto nuovo declassa una «chiusura» a «mitigazione», bisogna correggere tutte le menzioni «chiusa» di quella riserva nello stato, non solo aggiungere il verdetto in coda.

Nota dell'agente principale: R-903MR7-1 e la prima parte di R-903MR7-2 corrette in `reports/stato_progetto.md` nello stesso commit del merge, prima del segno; la descrizione della PR #427 allineata dopo il push (riferimento al «mergia»: messaggio di M1 del 30-11, non provabile dal repo, scritto così).

## §5 DELTA TEST DEL MOTORE

- `tests/test_unit_notte.py`: `238 passed` alla base 4c6b658 → `244 passed` (1f75c65) → `245 passed` (501f327) → `248 passed` (85feb38). Comando: `python -m pytest -q tests/test_unit_notte.py`.
- Il kernel non è toccato (`gas.py`, `brains/` invariati): `tests/test_unit_kernel.py` non importa `modules.notte`.
- Sul merge 00b65ea0: notte + crm + dotenv + esecutore + gate + manutenzione + sottofondo + voce_ascolto + voice_server + voice_stt + telegram `2566 passed` (le suite che citano il giro di notte); kernel `1225 PASS, 0 FAIL`.

## §6 STATO CI

`gh run list` non è disponibile qui (solo `gh api`): check-run lette con `gh api repos/Gasss23/Gas/commits/<sha>/check-runs`.

- 52bd8978, 944e8f4f: nessuna run su questi SHA (pushati insieme a 1f75c657).
- 1f75c657: unit-suite success; handoff-check failure (atteso: l'handoff della sessione precedente non dichiarava questi file).
- d7377a4a: nessuna run su questo SHA (pushato insieme a 501f3278).
- 501f3278: handoff-check failure (stesso motivo); esito/verifica/smista skipped (etichetta non ancora messa).
- 7ca63ee6 (primo commit di fine-task): unit-suite, handoff-check, verifica-bot success.
- 0e6d447d, 04a541b5: nessuna run su questi SHA (pushati insieme a 85feb382).
- 85feb382: unit-suite e handoff-check success; verifica-bot cancelled (testa cambiata durante la verifica).
- 21124be8 (secondo fine-task): unit-suite, handoff-check e verifica-bot success.
- 00b65ea0 (merge di main): handoff-check e smista success; unit-suite e verifica in_progress alla scrittura.
- Commit di fine-task con questo handoff: run non ancora disponibile alla scrittura dell'handoff.

## §7 RISERVE APERTE

- COSMETICA (preesistente, dalla #867-R7): il timer del tetto duro è troncato a 30 giorni, diverso dal valore configurato oltre i 30 giorni.
- R-896R7-1 COSMETICA: una riga di 114 caratteri nella docstring del modulo.
- R-896R7-2 COSMETICA: la docstring del test del doppio guasto dice «timer di sicurezza non armato», ma il guasto è simulato con `is_alive` (il caso reale lo prova la sonda della #896-R7).
- Dichiarato: tre guasti insieme (compito appeso, timer di sicurezza non armato, avviso appeso) lasciano il processo appeso.
- Dichiarata nella docstring (bot #408 V-3, 2° giro): l'avviso «INTERROTTO» non riporta i compiti già finiti nella notte e ultimo_giro.md non si scrive.
- Dichiarato (R-889R7-3): i timer non scattano mentre codice C tiene il GIL.
- Verdetti sulla testa 21124be8 (30-11): bot V-1 BASSA (unit-suite non finita: poi success) e V-2 COSMETICA (descrizione della PR: corretta) chiuse; verifica esterna V-1 BASSA = i tre guasti insieme (dichiarato, sopra), V-2 COSMETICA = R-896R7-1/2, V-3 COSMETICA (CI non finita: poi success) chiusa.
- Chiuse in questa sessione: bot #408 V-1/V-2/V-3/V-4, R-867R7-1, cosmetica del nome dopo il ciclo, R-889R7-1/2/3, R-891R7-1/2/3, bot #427 V-1/V-2 (su 7ca63ee6 e su 21124be8), verifica esterna #427 V-1 (su 7ca63ee6) e V-3 (su 21124be8), R-895R7-1/2/3, R-903MR7-1/2.
- Riportati in `reports/stato_progetto.md` dalla #431 (regola 3): bot su e523d0c1 V-1 BASSA (margine del 10% sul tetto del forte non legato al costo del piano: mitigazione, aperta) e V-2 COSMETICA (test di `_forte_senza_conto` mancante, aperta).
- Riportata in `reports/stato_progetto.md` dall'handoff della #414 (regola 3): verifica esterna #414 V-4 COSMETICA.

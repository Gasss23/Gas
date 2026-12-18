# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-18 — firma su tutto il compito in coda (secondo passaggio di M1 sulla #514; sotto-chat di M1); aggiornato dopo il secondo passaggio di M1 sulla #515 (punto 2: registro illeggibile)

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #515 (https://github.com/Gasss23/Gas/pull/515) secondo CLAUDE.md §10 (numero e URL da `gh api repos/Gasss23/Gas/pulls`, POST del 18-12). Fetta di sicurezza: secondo passaggio di M1 fatto (nessuna alta; punto 2 chiuso in 59a77204, gli altri nello stato per decisione di M1); M1 la mergia quando bot e verifica esterna sulla testa nuova non hanno riserve medie.
2. Dopo il merge, sul Mac: `git pull` in `~/Gas` e SUBITO il riavvio del bot Telegram e del server voce (un processo vecchio scrive compiti senza firma, che il codice nuovo rifiuta).

---

## §1 SCOPE & ESITO FETTE

- **Fetta 1 — (1) di M1: firma su voce, stato e creato (firma su tutto il compito, compiti non firmati che non partono)**: `FATTA`
- **Fetta 2 — (2) di M1: controllo unico della coda**: `FATTA`
- **Fetta 3 — (3) di M1: default prudenti senza `pronto`**: `FATTA`
- **Fetta 4 — (4) di M1: `.gas_sottofondo` nella lista negata del kernel**: `FATTA`
- **Fetta 5 — Bot #514 V-1 e V-3; riserve #1036 (file letto, registro dei compiti partiti, rifiuto se la firma è impossibile)**: `FATTA`
- **Fetta 6 — (2) del secondo passaggio di M1 sulla #515: registro `eseguiti` illeggibile = coda ferma in pausa con avviso; `_segna_eseguito` sui byte** (= R-1037-1, V-2 della verifica esterna #515): `FATTA`
- **(1), (3)-(7) di M1 sulla #515, bot #515 V-1/V-2/V-3, verifica esterna #515 V-1/V-3, R-1038-515-1/2, R-1036-5, R-1037-2/3/4**: `DEFERITA — basse e cosmetiche, per decisione di M1 solo nello stato (reports/stato_progetto.md)`

---

## §2 GIT DIFF --STAT (sessione)

BASE = 4dbcacca (main dopo il merge della #514; ramo impilato sulla #514 e riallineato con rebase).

```
 .claude/agents/memoria_revisore.md |   6 +
 gas.py                             |  28 ++--
 modules/sottofondo/__init__.py     | 237 +++++++++++++++++++++--------
 modules/telegram/bot.py            |   3 +-
 reports/bacheca.md                 |   1 +
 reports/diff_sessione.md           |  19 ++-
 reports/handoff.md                 | n/d
 reports/stato_progetto.md          |  13 +-
 reports/ultimo_report.md           |  34 +++--
 tests/test_unit_sottofondo.py      | 295 +++++++++++++++++++++++++++----------
 tests/test_unit_telegram_voce.py   |   7 +-
```

NB: la riga di `reports/handoff.md` porta `n/d` (il suo conteggio non è misurabile mentre si scrive) e la riga di totale è tolta (regola «n/d», decisione dell'operatore del 2026-10-24).

## §3 GIT LOG --ONELINE (sessione)

```
59a77204 sottofondo: registro dei compiti eseguiti illeggibile ferma la coda con avviso
da717f42 chore(revisore): memoria review #1038 — APPROVATO CON RISERVE
dbc3f84b chore(revisore): memoria review #1038 — APPROVATO CON RISERVE
d3c916b4 docs(fine-task): report della firma su tutto il compito in coda, PR #515
6e3fa608 chore(revisore): memoria review #1037 — APPROVATO CON RISERVE
593a0cc5 fix(sottofondo): firma sul file letto, registro dei compiti già partiti
e5162a5e chore(revisore): memoria review #1036 — APPROVATO CON RISERVE
db83099e fix(sottofondo): firma su tutto il compito, controllo unico, default prudenti
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione. I commit sono stati riapplicati sopra main 4dbcacca dopo il merge della #514 (gli SHA citati come HEAD nei verdetti, 98fd2e0c e cfb7f03e, sono quelli di prima del rebase; contenuto invariato).

## §4 VERDETTO DEL REVISORE (per commit motore)

Commit 59a77204 (registro illeggibile, punto 2 di M1 sulla #515): review numerata #1038 dal revisore (qui #1038-515, perché il numero #1038 è anche della review della notte su un altro ramo), verdetto integrale:

## VERDETTO: APPROVATO CON RISERVE

Il punto (2) di M1 sulla #515 (= R-1037-1 e V-2 della verifica esterna #515) è chiuso. Restano una riserva BASSA e una COSMETICA. Nessuna delle due blocca il merge e, come ha deciso M1, vanno solo scritte in stato_progetto.md.

**Cosa ho esaminato.** Il diff staged su `claude/sottofondo-coda-firma`, sopra d3c916b4: 2 file, +72/−13. L'impronta sha256 del diff inizia con 84eee195 ed è la stessa prima e dopo la review. Nel worktree questi file sono identici all'indice. Prima della review ho letto CLAUDE.md, stato_progetto.md (righe sulla #515) e la mia memoria (lezioni da #1032 a #1037).

**Prove fatte**
- Test: sottofondo 354 passati; telegram_voce + gate 1067 passati; kernel 1438 PASS e 0 FAIL.
- Mutanti: ho provato 9 modifiche sbagliate apposta su una copia nello scratchpad e la suite le ha fermate tutte e 9:
  - `except OSError` al posto di `except Exception`;
  - registro illeggibile trattato come vuoto;
  - pausa tolta;
  - avviso tolto;
  - ramo None tolto in avvia_prossimo;
  - guardia di _fila_valida tolta;
  - riparazione silenziosa in _segna_eseguito;
  - file assente trattato come illeggibile;
  - `errors="replace"` nella lettura.

**Elementi del diff esaminati**
1. `modules/sottofondo/__init__.py:1327` — `_eseguiti` restituisce `Optional[set]`: file assente = insieme vuoto, qualunque altra eccezione = None con log. Rischio esaminato: un registro mai creato non deve fermare la coda alla prima installazione; il mutante «file assente = illeggibile» fa fallire la suite. Byte non UTF-8, permessi ed errori di disco finiscono tutti in None. — ok
2. `modules/sottofondo/__init__.py:1353` — `_segna_eseguito` lavora sui byte e conserva le righe rovinate. Rischio esaminato: una riparazione silenziosa farebbe dimenticare gli id rovinati; il test controlla i byte esatti del file. La scrittura resta tmp + os.replace con permessi 0600. — ok
3. `modules/sottofondo/__init__.py:1452` — `_fila_valida` con registro illeggibile restituisce [] senza chiudere nessun compito. Rischio esaminato: compiti buoni chiusi «ko» per colpa di un file rovinato; non succede. — ok
4. `modules/sottofondo/__init__.py:1507` — avvia_prossimo legge il registro sotto il lock; se è None mette la coda in pausa ed esce. Rischio esaminato: deadlock, perché _metti_in_pausa chiama in_fila e scrive il file della pausa sotto il lock; in_fila non prende il lock, quindi nessun deadlock. — ok
5. `modules/sottofondo/__init__.py:1536` — l'avviso parte nel finally, dopo `_sblocca`, cioè fuori dal lock (coerente con V-1 della #514). Rischio esaminato: avvisi ripetuti; vedi R-1038-1. — riserva
6. `tests/test_unit_sottofondo.py:3950` — il test nuovo copre: nessun avvio, nessuna chiusura, pausa, un solo avviso, nessun secondo avviso nei turni dopo, _fila_valida chiamata da sola, registrazione sui byte, ripartenza dopo la sistemazione del file. — ok

Contesto (file non toccati): `gas.py:6675` chiama controlla a ogni turno, con `operatore` vero solo nei turni dell'operatore; `gas.py:1804` (motivo_coda_ferma) chiama `notifica_possibile` senza `in_piu`.

**Finding**

- **R-1038-1 BASSA** — L'avviso «coda ferma» riparte a ogni turno dell'operatore, perché `riprendi_coda` toglie la pausa e avvia_prossimo la rimette. Ogni avviso consuma il tetto giornaliero delle notifiche, che è condiviso e vale 5 di default (`modules/telegram/avviso.py:36`).
  - Sonda col modulo avviso vero (invio finto), 8 turni dell'operatore con registro rovinato: 5 avvisi identici, poi il tetto del giorno è esaurito. Da lì `avvisa_operatore` del modello viene negato («tetto di 5 notifiche al giorno raggiunto»), e la cosa si ripete ogni giorno finché il file non viene sistemato. Dal 6° turno la pausa sparisce perché `pronto` ferma prima della lettura del registro.
  - L'operatore viene comunque informato, quindi l'obiettivo di M1 è raggiunto, ma il costo sul tetto condiviso non è dichiarato.
  - Correzione possibile in una fetta futura: un segno «già avvisato per il registro rovinato», tolto quando `_eseguiti` torna leggibile. Altrimenti va dichiarato nello stato e nell'handoff.
  - Con lo stesso limite di 5: se anche la scrittura della pausa fallisce (disco in sola lettura), l'avviso parte a ogni turno, non solo a quelli dell'operatore.
- **R-1038-2 COSMETICA** — Due imprecisioni:
  - `modules/sottofondo/__init__.py:1596`: /coda dice «La coda è in pausa dopo un compito non riuscito: riparte col tuo prossimo messaggio». Col registro rovinato è falso, e dopo l'esaurimento del tetto la pausa sparisce e /coda non dice la causa.
  - In `_fila_valida`, `gia=None` vuol dire sia «non passato» sia «illeggibile». Chi passa il None ottenuto da `_eseguiti` provoca una seconda lettura e un doppio log; l'esito ([]) è lo stesso. Oggi nessun chiamante lo fa.

Wall of Shame: nessuna violazione. `[-(ESEGUITI_MAX - 1):]` taglia una lista del registro, non la cronologia della chat, ed era già presente. Nessun output dei tool simulato. Tutte le eccezioni restano intercettate e loggate (§9). gas.py non è toccato.

**Rischi esclusi**
- Un vero guasto del disco (EIO) e il registro con permessi 0000 non li ho riprodotti: ho simulato solo byte non UTF-8, e nella sandbox gira root, che ignora i permessi. Il ramo `except Exception` li copre per costruzione.
- Una corruzione che produce UTF-8 valido ma id storpiati non è rilevabile da questa modifica: un compito così potrebbe ripartire. Resta la firma HMAC sull'id.
- Due processi (bot e server voce) che passano insieme il controllo `_in_pausa` fuori dal lock possono mandare un avviso doppio: non l'ho sondato. È la stessa causa di R-1032-3 (nessun ricontrollo della pausa sotto il lock).
- Il comportamento sul Mac non l'ho verificato.

**Memoria del revisore.** Ho aggiunto la riga contatore #1038 e una lezione in `/home/user/Gas/.claude/agents/memoria_revisore.md`. Sono finite sul ramo con due commit fatti dallo script della memoria, che toccano solo quel file:
- dbc3f84b: la prima versione della riga diceva per errore «non registrata in git»;
- da717f42: correzione di quella frase.

Il primo tentativo, nello stesso comando dell'aggiunta, era stato fermato dal gate di review; il secondo, lanciato da solo, è passato. L'indice è intatto (impronta ancora 84eee195), quindi il marcatore della review si può generare sul diff attuale. HEAD ora è da717f42, non più d3c916b4.

---

Commit db83099e (firma su tutto il compito; prima del rebase e221a575): review #1036, verdetto integrale:

## VERDETTO: APPROVATO CON RISERVE

Review #1036. Ho letto CLAUDE.md (sezioni 5, 8 e 9), la memoria del revisore (righe da #1030 a #1035 e le lezioni) e lo stato, solo le parti sulla coda. Il diff è quello staged su `claude/sottofondo-coda-firma`, sopra 98fd2e0c: 5 file, +232/−143. Lo sha256 è 495725d9, uguale alla copia staged1036.diff, sia prima sia dopo la riga di memoria; worktree uguale all'indice. Niente slicing della storia, niente output di strumenti simulati, cap delle 10 iterazioni e `_get_window` non toccati.

Ho rifatto i test sull'indice esportato: kernel 1438 PASS, 0 FAIL; sottofondo + telegram_voce 561 passed.

**Elementi del diff esaminati**

- `modules/sottofondo/__init__.py:1299` — `_scrivi_compito`, il punto unico che firma i file dei compiti.
  - Rischio: una scrittura del file del compito che non passa da qui.
  - Esito: ok. Ho cercato tutte le scritture: le righe 1162 e 1447 scrivono il posto, la 1741 il file ATTIVO, le 329, 404, 686, 805 e 1324 altri file. Resta solo `segna_letti` (`modules/sottofondo/__init__.py:2011`), che cambia `letto_a_voce`: il campo non è firmato, quindi è giusto così.
  - Mutanti uccisi, ognuno sostituendo `_scrivi_privato`: scrittura in_corso, scrittura di `avvia_prossimo`, scrittura finale.

- `modules/sottofondo/__init__.py:1309` — il file da scrivere si ricava da `job["id"]`, non dal file letto.
  - Esito: riserva R-1036-1.

- `modules/sottofondo/__init__.py:1267` — `CAMPI_FIRMATI`.
  - Rischio: un campo che conta resta fuori dalla firma.
  - Esito: ok per stato, voce, creato e contaminato (mutanti «campo tolto» uccisi uno per uno). Su id: riserva R-1036-2.

- `modules/sottofondo/__init__.py:1395`, `modules/sottofondo/__init__.py:1408`, `modules/sottofondo/__init__.py:1543` — chiusura dei compiti non firmati.
  - Rischio: un percorso che rifirma un file manomesso e lo rende avviabile.
  - Esito: ok. Si rifirma solo dopo il controllo della firma (`modules/sottofondo/__init__.py:603`, `modules/sottofondo/__init__.py:1733`, `_fila_valida`) oppure con stato «ko». Non esiste un passaggio da ko a un compito avviabile: si avvia solo da `in_fila`, cioè `in_attesa` (`modules/sottofondo/__init__.py:1209`), o da `_riprendi`, solo in_coda o in_corso.

- `modules/sottofondo/__init__.py:1431` — `pronto` ora è obbligatorio.
  - Rischio: i chiamanti veri si fermano.
  - Esito: ok. Il kernel lo passa (`gas.py:6318`, `gas.py:6675`), l'avvio del computer anche (`gas.py:8838`). Il figlio lo passa con `GasKernel.per_sottofondo`, che ha il metodo (`gas.py:6168`). La ripresa al boot del compito attivo non dipende da `pronto`.
  - Mutanti uccisi: default aperto, default del boot, `_motivo_dal_kernel` sulle sole notifiche.

- `gas.py:1792` e `gas.py:6304` — `motivo_coda_ferma`, il controllo unico.
  - Rischio: comportamento diverso dalle due copie di prima.
  - Esito: ok. Frasi identiche, eccezioni gestite (§9). «Tetto del kernel sostituito da quello del modulo» e «tetto ignorato» sono uccisi da T131d.

- `modules/sottofondo/__init__.py:1461` — bot V-1, un solo avviso nel `finally`, dopo `_sblocca`.
  - Esito: ok. L'avviso parte anche quando la fila risulta vuota, e il testo porta solo i motivi, mai i testi dei compiti. Il mutante «senza avviso» è ucciso. «Fuori dal lock» l'ho verificato leggendo il codice, non con un mutante.

- `modules/telegram/bot.py:1160` — bot V-3, solo `"private"`.
  - Esito: ok, il mutante `in (None, "private")` è ucciso.

- `tests/test_unit_sottofondo.py:3702`, `tests/test_unit_sottofondo.py:3727`, `tests/test_unit_sottofondo.py:3758`, `tests/test_unit_sottofondo.py:3490` — test nuovi e convertiti.
  - Rischio: test diventati vacui.
  - Esito: ok. Ogni manomissione uccide il suo mutante. I test convertiti a `_scrivi_compito` restano vivi: tolto il controllo della durata in `_riprendi`, fallisce `test_ripresa_negata_oltre_la_durata_dalla_prima_creazione`; tolto quello di `rimasti` in `_esegui`, fallisce `test_tetto_gia_superato_alla_partenza`. Senza la firma passerebbero per il motivo sbagliato.

**Riserve**

- **R-1036-1 (BASSA, regressione rispetto a HEAD, fix di una riga, da chiudere preferibilmente qui).** `_scrivi_compito` scrive su `<job["id"]>.json` (`modules/sottofondo/__init__.py:1309`). Invece `annulla` (`modules/sottofondo/__init__.py:1536`), `_esegui` (`modules/sottofondo/__init__.py:1722`) e `_riprendi` (`modules/sottofondo/__init__.py:581`) leggono il file per nome. Solo `in_fila` controlla che l'id coincida col nome del file.
  - Sonda: nel file del compito A metto come id quello del compito B, in fila. `esegui(A)` lo rifiuta, ma `annulla` scrive «ko» e firma nel file di **B**: il compito vero di B è distrutto, e A resta «in_coda». A HEAD lo stesso file manomesso era innocuo.
  - Correzione: passare a `_scrivi_compito` il percorso letto, oppure richiedere `job.get("id") == ident` in `_esegui`, `annulla` e `_riprendi`.

- **R-1036-2 (BASSA, recidiva di R-1032-2 e R-1034-2).** Le modifiche a `_riprendi` non hanno test: «firma tolta» (`modules/sottofondo/__init__.py:603`) e «scrittura con `_scrivi_privato`» (`modules/sottofondo/__init__.py:607`) sopravvivono, 561/0.
  - Il secondo mutante rompe OGNI ripresa di un compito in_corso. Sonda: il figlio rifiuta il compito ripreso come «non firmato», ed è proprio il rischio «firma rotta, compito vero che non parte». Il codice di oggi è giusto (provato fino al figlio), ma non c'è nessun test a guardia.
  - Sopravvive anche «id fuori da `CAMPI_FIRMATI`».

- **R-1036-3 (BASSA, da dichiarare).** La firma copre lo stato ma non ha un elemento monouso.
  - Sonda: salvo la copia del file quando il compito è in_attesa; il compito finisce («ok»); riscrivo la copia; `avvia_prossimo` lo fa ripartire, ed è pulito.
  - Per farlo serve leggere il file 0600: è la stessa capacità di R-1034-4. Ma la docstring (`modules/sottofondo/__init__.py:49`) e quella di `_firma` («rimesso in fila a mano dopo la fine») promettono più di così: correggere il testo, oppure tenere un registro degli id già eseguiti.

- **R-1036-4 (BASSA).** Con la chiave rovinata o non scrivibile, `accoda` e `metti_in_fila` rispondono che è andato tutto bene, poi il compito viene rifiutato con l'avviso «scritto da fuori o alterato», che è falso (sonda). Il log di `modules/sottofondo/__init__.py:1226` dice ancora «i compiti girano contaminati»: oggi non girano affatto. Prima giravano contaminati: la fetta è passata a «fermo», ed è una scelta da dichiarare.
  - Correzione: con la firma impossibile, rifiutare subito in `accoda` e `metti_in_fila` con un messaggio chiaro. Aggiornare il log, la docstring di `_chiave` e il nome del test `tests/test_unit_sottofondo.py:3830`.

- **R-1036-5 (BASSA, da dichiarare nello stato e nell'handoff, più «Da fare sul Mac»).** Compiti in volo al momento dell'aggiornamento (sonde con il modulo di HEAD):
  - quelli in fila si chiudono tutti «ko» con un avviso;
  - uno in_coda viene rifiutato con l'avviso «scritto da fuori»;
  - uno in_corso col processo morto non viene ripreso e si chiude «interrotto»;
  - un processo vecchio non riavviato (bot Telegram, server voce, terminale aperto) scrive compiti senza firma, e il figlio nuovo li rifiuta TUTTI;
  - un figlio vecchio che finisce riscrive il compito successivo senza rifirmarlo, e quel compito viene rifiutato.
  - Quindi: `git pull`, poi riavvio immediato dei servizi.

- **R-1036-6 (COSMETICA).** `.gas_sottofondo` in `gas.py:2960` è difesa in profondità. La lettura era già negata dal cancello a HEAD (sonda su 4 percorsi: «questo file non si può leggere»); ora cambia solo il messaggio. Il mutante «voce tolta» sopravvive, 1438/0. Non va presentata come protezione nuova (lezione #1034).

- **R-1036-7 (COSMETICA).** Il rifiuto in `_esegui` di un compito non firmato non mette in pausa la fila: coerente, perché non è un guasto del cervello forte (sonda: il compito successivo parte al turno dopo). Ma il commento delle uscite che non sono fallimenti (`modules/sottofondo/__init__.py:1618`) non lo elenca.

**Rischi esplicitamente esclusi**

- Mac non verificato: servizi launchd, riavvio vero di bot e server voce, Telegram vero, `claude -p` vero. Non riproducibili qui.
- Stress concorrente del lock non rifatto: la logica del lock non cambia, solo l'avviso dopo `_sblocca`. Il mutante che avevo costruito per «avviso dentro il lock» era sbagliato (toglieva `_sblocca` e bloccava tutto) e il suo esito l'ho scartato.
- Compiti con surrogati spaiati: `_firma` solleva come già `_scrivi_privato` a HEAD (preesistente), non approfondito.

È una fetta di sicurezza: per il merge serve il secondo passaggio.

Memoria: ho aggiunto la riga #1036 e una lezione in coda a /home/user/Gas/.claude/agents/memoria_revisore.md, solo nel working tree: niente stage, niente commit, come chiesto. Sonde e mutanti sono in /tmp/claude-0/s/503663808920/scratchpad/sonde1036/.

Commit 593a0cc5 (riserve #1036; prima del rebase cb300ac9): review #1037, verdetto integrale:

## VERDETTO: APPROVATO CON RISERVE

Review #1037, secondo giro della #1036. Ho controllato il diff staged su `claude/sottofondo-coda-firma` sopra cfb7f03e: 2 file, +141/−27. Lo sha256 del diff è c2df8f78, uguale alla copia `/tmp/claude-0/s/503663808920/staged1037.diff` sia prima sia dopo la mia riga di memoria; worktree e indice coincidono. Prima della review ho fatto le letture obbligatorie: CLAUDE.md sezioni 5, 8 e 9, `reports/stato_progetto.md` letto in modo mirato (sottofondo, #514) e la memoria del revisore fino alla #1036.

**Elementi del diff esaminati**

1. `modules/sottofondo/__init__.py:1322`: `_scrivi_compito` ricava il file da `nome` quando c'è. Rischio esaminato: restano chiamanti senza `nome` che scrivono sull'id letto dentro il file? Restano `_fila_valida`, `avvia_prossimo` e `_svuota_fila`, ma ricevono i compiti solo da `in_fila`, che scarta i file il cui id non coincide col nome del file (`modules/sottofondo/__init__.py:1218`). Esito: ok. Due mutanti uccisi: «nome ignorato» e «annulla senza nome».
2. `modules/sottofondo/__init__.py:1781`: `_esegui` rifiuta un compito il cui id non è quello del file, prima che parta. Rischio esaminato: una copia firmata di B messa nel file di A parte? No. Il mutante che toglie il controllo dell'id lo uccide `tests/test_unit_sottofondo.py:3885`, e il test controlla davvero che B resti intatto e che A finisca «ko». Esito: ok.
3. `modules/sottofondo/__init__.py:1443`: `_fila_valida` chiude «ko» un compito in fila il cui id è già nel registro, con il motivo «compito già eseguito». Rischio esaminato: falsi positivi su compiti veri. Non ce ne sono: un id entra nel registro solo in `_esegui`, quando il compito passa a in_corso, e gli id sono unici (orario più 3 byte casuali). Esito: ok. Il test `tests/test_unit_sottofondo.py:3903` uccide tre mutanti: registro ignorato, registro non scritto, registro scritto altrove.
4. `modules/sottofondo/__init__.py:1336`: `_segna_eseguito` scrive in un file temporaneo 0600 e poi fa `os.replace`, tiene 2000 righe e non solleva mai eccezioni. Rischio esaminato: la pulizia periodica cancella il registro o lascia temporanei in giro? `_pulisci_vecchi` toglie i file `.tmp.` (`modules/sottofondo/__init__.py:1074`) e non tocca `eseguiti`, che non ha suffisso `.json`. Esito: ok. Il test `tests/test_unit_sottofondo.py:3918` uccide i mutanti «senza tetto» e «permessi 0644». L'aggiunta al registro è fatta dopo la scrittura firmata, in `modules/sottofondo/__init__.py:1792`: esito ok.
5. `modules/sottofondo/__init__.py:1164` e `modules/sottofondo/__init__.py:1404`: con la chiave rovinata, `accoda` e `metti_in_fila` rispondono subito `NON_FIRMABILE`, prima di prendere il posto o il lock. Rischio esaminato: il kernel scambia il rifiuto per «occupato» e prova a mettere in fila? No: `gas.py:6284` restituisce ogni rifiuto diverso da `OCCUPATO`, e la chiamata sta sotto un try. Esito: ok. Entrambi i mutanti sono uccisi da `tests/test_unit_sottofondo.py:3830`.
6. `tests/test_unit_sottofondo.py:3928` e `tests/test_unit_sottofondo.py:3938`: con questi test i due mutanti della R-1036-2 rimasti vivi nella #1036 ora muoiono («firma tolta in `_riprendi`» e «scrittura senza firma»). Esito: ok.
7. `modules/sottofondo/__init__.py:1331`: riserva R-1037-1, vedi sotto.
8. `modules/sottofondo/__init__.py:609`: riserva R-1037-2, vedi sotto.

**Verifiche rifatte**

- Indice esportato in `/tmp/claude-0/s/503663808920/scratchpad/r1037/src`.
- Test sottofondo + telegram_voce: 566 passed.
- Test del kernel (`tests/test_unit_kernel.py`): 1438 PASS, 0 FAIL.
- Mutanti: 14 provati, 12 uccisi, 2 vivi. I vivi sono «controllo dell'id in `_riprendi` tolto» e «`_riprendi` senza nome». Il secondo è equivalente finché c'è il controllo dell'id.
- Sonde in `/tmp/claude-0/s/503663808920/scratchpad/r1037/sonda.py`.
- Antipattern (sezione 5): nessuno slicing della history, nessuna simulazione dell'output dei tool.
- Guardrail (sezioni 8 e 9): cap delle 10 iterazioni, `_get_window` e fallback dei provider non sono toccati.

**Riserve**

- **R-1037-1, BASSA**: `_eseguiti` intercetta solo `OSError` (`modules/sottofondo/__init__.py:1331`). Se il file del registro contiene byte che non sono UTF-8, solleva `UnicodeDecodeError`, contro il «Mai eccezioni» del suo docstring.
  - Sonda: `avvia_prossimo` restituisce None a ogni turno e la fila non parte più. Il log dice solo «avvio del prossimo compito non riuscito: 'utf-8' codec…».
  - `_segna_eseguito` legge il file prima di riscriverlo, fallisce allo stesso modo e quindi non lo ripara mai.
  - Nessun crash e lato prudente, ma il blocco è permanente finché qualcuno non toglie il file a mano.
  - Correzione: `except (OSError, ValueError)` in `_eseguiti`, e in `_segna_eseguito` trattare un file illeggibile come vuoto, scrivendolo nel log.
- **R-1037-2, BASSA**: il controllo dell'id in `_riprendi` (`modules/sottofondo/__init__.py:609`) non ha un test: il mutante che lo toglie resta vivo, 566/0.
  - Sonda con la copia di B nel file di A, A in_corso e processo morto. Col controllo: A «ko» e B intatto. Senza: all'operatore arriva «lo riprendo» e subito dopo il figlio rifiuta il compito.
  - La sonda 3 si può trasformare direttamente in test.
- **R-1037-3, BASSA, da dichiarare nello stato e nell'handoff**: il registro chiude il replay solo per la fila, non per la ripresa.
  - Sonda: si salva la copia firmata della versione in_corso e il posto con un pid morto, li si rimette a posto dopo che il compito è finito «ok», e `controlla` riprende il compito (stato in_coda, figlio avviato).
  - Il limite è la durata massima contata da «creato»: 60 minuti di default, fino a 30 giorni con `GAS_SOTTOFONDO_MAX_MIN`. Il campo `riprese` non è firmato, quindi si può azzerare.
  - Il docstring di `_firma` (`modules/sottofondo/__init__.py:1283`) dice che il registro protegge contro «la copia intera» e non precisa «dalla fila».
  - Dopo 2000 partenze, una copia vecchia della versione in_attesa esce dal registro e può ripartire dalla fila.
  - Per sfruttarlo serve poter scrivere in `.gas_sottofondo`, cartella negata agli strumenti del modello: è difesa in profondità, come per la R-1036-6.
  - Chiusura futura possibile: un registro dei compiti chiusi (ok/ko) controllato anche in `_riprendi`.
- **R-1037-4, COSMETICA**:
  - `_eseguiti -> set` invece di `Set[str]` (sezione 4 di CLAUDE.md).
  - `[-(ESEGUITI_MAX - 1):]` con il valore 1 terrebbe tutte le righe; la costante però non viene dall'ambiente, quindi non si raggiunge.
  - Il valore restituito da `_scrivi_compito` non lo usa nessuno.
  - Nella sonda 3 l'avviso riporta il titolo di B per il posto di A (effetto della manomissione).
- R-1036-5 (compiti in volo durante l'aggiornamento, servizi da riavviare subito dopo il pull) e R-1036-6 (difesa in profondità, nessuna protezione nuova): restano da scrivere nello stato e nell'handoff, come annunciato.

**Rischi esclusi**

- Non ho rifatto i test di `tests/test_unit_gate.py`: il diff non tocca il cancello, quindi riporto l'esito del chiamante (1420 passed sui tre file).
- Comportamento sul Mac e sulla VPS con bot e server voce non riavviati: non riproducibile qui (è la R-1036-5).
- Corse fra più processi su `_segna_eseguito`: analizzate a lettura e non provate con una sonda. Il compito in corso è sempre uno solo e la scrittura con `os.replace` è atomica; il caso peggiore è perdere una riga del registro.

**Memoria**: ho aggiunto in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md` la riga #1037 e una lezione (registro letto in UTF-8 in una funzione «Mai eccezioni»; registro monouso chiuso su un solo percorso d'avvio). È solo nel working tree: non messa in stage, non committata, e `commit_memoria_revisore.sh` non l'ho lanciato, come mi hai chiesto. Lo staged non è cambiato, sha256 c2df8f78.

File utili:
- `/home/user/Gas/modules/sottofondo/__init__.py`
- `/home/user/Gas/tests/test_unit_sottofondo.py`
- `/tmp/claude-0/s/503663808920/scratchpad/r1037/mut.py`
- `/tmp/claude-0/s/503663808920/scratchpad/r1037/sonda.py`

## §5 DELTA TEST DEL MOTORE

- Kernel (`tests/test_unit_kernel.py`, script): 1438 PASS → 1438 PASS, 0 FAIL.
- `tests/test_unit_sottofondo.py`: 343 → 353 passed (test della firma, delle manomissioni, del replay, della ripresa, del registro; i test che simulano stati scritti dal kernel passano da `_scrivi_compito`).
- Dopo il rebase: sottofondo + Telegram voce + cancello + notte 1699 passed.
- Correzione del registro (59a77204): `tests/test_unit_sottofondo.py` 353 → 354 passed; Telegram voce + notte + cancello 1346 passed; kernel 1438 PASS, 0 FAIL (rilanciato dal revisore).
- Nessun FAIL fuori scope.

## §6 STATO CI

Check sulla testa precedente d3c916b4 (`gh api repos/Gasss23/Gas/commits/d3c916b4/check-runs`):

```
verifica-bot completed success
unit-suite completed success
handoff-check completed success
```

- d3c916b4: bot APPROVATO CON RISERVE (pullrequestreview-6413440415), verifica esterna APPROVATO CON RISERVE (issuecomment-7845489427), CI verde.
- 59a77204 e il commit di fine-task che contiene questo file: run non ancora disponibili alla scrittura dell'handoff.

## §7 RISERVE APERTE

- R-1036-5 BASSA: compiti in volo all'aggiornamento (quelli senza firma non partono più e si chiudono con un avviso; un processo vecchio non riavviato scrive compiti senza firma): dopo il pull riavviare SUBITO bot e server voce.
- R-1038-515-1 BASSA: l'avviso «coda ferma» per registro illeggibile riparte a ogni messaggio dell'operatore e consuma il tetto giornaliero delle notifiche (5), finché il file non è sistemato o spostato.
- R-1038-515-2 COSMETICA: /coda dice «in pausa dopo un compito non riuscito» anche per il registro illeggibile; `gia=None` ambiguo in `_fila_valida`.
- Secondo passaggio di M1 sulla #515, punti (1), (3)-(7), e bot/verifica esterna #515: basse e cosmetiche, elencate in reports/stato_progetto.md.
- R-1037-2 BASSA: il controllo dell'id in `_riprendi` senza test.
- R-1037-3 BASSA: il registro chiude il replay solo dalla fila, non dalla ripresa (serve scrivere nella cartella negata al modello).
- R-1037-4 COSMETICA: tipi e valore di ritorno non usato.
- R-1036-6: `.gas_sottofondo` nella lista del kernel è difesa in profondità (la lettura era già negata dal cancello).
- Chiuse: (1)-(4) di M1 sulla #514, bot #514 V-1 e V-3, R-1036-1/2/3/4/7; punto (2) di M1 sulla #515 (= R-1037-1, V-2 della verifica esterna #515).

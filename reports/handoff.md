# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-19 — Mac portato a e1388d9b: fatti sul Mac e riavvii; main unito dopo #503, #519, #507, #509 e #526 (chat CRM, PR #528, solo documenti)

---

## §0 DECISIONI UMANE RICHIESTE

1. Nessuna decisione nuova. Merge della PR #528 secondo CLAUDE.md §10 (solo documenti; la mergia l'agente col merge autonomo esteso se il bot è verde e le riserve sono solo basse o cosmetiche).
2. Sul Mac (operatore): i passi di «Pull e riavvii» in «Da fare sul Mac» di `reports/stato_progetto.md` (pull, SUBITO server voce e bot Telegram come servizio, poi ascolto, pagina e CRM, servizio della coda, `/clear` e `/coda`).

---

## §1 SCOPE & ESITO FETTE

- **Fatti sul Mac del 19-12 nello stato** (pull a e1388d9b, terza stash della memoria del revisore, ascolto riavviato, bot Telegram acceso a mano, etichetta sbagliata del server voce data dall'agente e corretta): `FATTA`.
- **Riga «Pull e riavvii» riscritta** (un solo pull, SUBITO server voce e bot Telegram, servizio della coda): `FATTA`.
- **Verdetti finali del bot su #500, #503, #519, #507, #509, #526 e riserve dei §7 scartati**: `FATTA`.
- **«PR aperte» e «Su main» allineate via API**: `FATTA`.
- **Quattro merge di main** (61c650b3, 621226cd, ff2cf804, 4207fd6c): `FATTA` — review #1062-CRM, #1064-CRM, #1066-CRM e #1067, APPROVATO CON RISERVE; riserve chiuse nei commit dopo ogni merge (solo reports/ e memoria).
- **Riavvii sul Mac**: `NON FATTA — li fa l'operatore`.

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |  12 +-
 reports/bacheca.md                 |   2 +
 reports/diff_sessione.md           |  20 +-
 reports/handoff.md                 | n/d
 reports/stato_progetto.md          |  60 +++--
 reports/ultimo_report.md           |  35 +--
```

NB: regola «n/d» — il conteggio di `reports/handoff.md` non è misurabile al momento della scrittura; riga di totale tolta. Base: 4207fd6c (main dopo il merge della #526, unito nel ramo con 16f7779c); nella sessione la base è stata prima e1388d9b, poi 61c650b3, 621226cd e ff2cf804. Nella memoria del revisore le due righe #1064 della #526 risultano tolte e rimesse solo perché ora stanno dopo le nostre: il contenuto è invariato.

## §3 GIT LOG --ONELINE (sessione)

```
16f7779c Merge origin/main 4207fd6c (#509, #526) in claude/nifty-galileo-3k7kbm (PR #528)
44019933 fine-task: report e handoff della #528 dopo il merge di main (#507)
c60dd0ff stato: bot subito dopo il server voce (R-1066-1), R-1028S-2 chiusa (R-1066-2), tetto 15 s nella riga della #506, bacheca sui numeri delle review
a6d630f9 Merge origin/main ff2cf804 (#507) in claude/nifty-galileo-3k7kbm (PR #528)
80dca120 fine-task: report e handoff della #528 dopo il merge di main (#519), R-1064-1..4 e bot su f5ebfbd9 chiuse
060e6e7e Merge origin/main 621226cd (#519 con #518) in claude/nifty-galileo-3k7kbm (PR #528)
f5ebfbd9 fine-task: report e handoff della #528 dopo il merge di main (#503), R-1062-1..4 chiuse
3fb32b40 Merge origin/main 61c650b3 (#503) in claude/nifty-galileo-3k7kbm (PR #528)
e165eb9d stato: #524 e #527 su main, «cinque» merge nella riga della #493 (bot #528 V-1, V-2)
d5f3a58b fine-task: handoff della sessione (Mac a e1388d9b)
47e00cd9 stato: Mac a e1388d9b, fatti sul Mac del 19-12 e riavvii che restano
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione. Nei messaggi dei commit le review della chat CRM hanno i numeri senza suffisso (#1062, #1064, #1066, R-106n-m): sono quelle poi rinominate #1062-CRM, #1064-CRM e #1066-CRM (R-106nCRM-m), perché gli stessi numeri li hanno usati in parallelo #519 e #526.

## §4 VERDETTO DEL REVISORE (per commit motore)

Nessun file del motore cambiato dal ramo: i commit che portano file del perimetro sono i quattro merge di main 3fb32b40, 060e6e7e, a6d630f9 e 16f7779c (file identici a origin/main 61c650b3, 621226cd, ff2cf804 e 4207fd6c). Verdetti integrali delle quattro review; nei testi le tre della chat CRM hanno il numero senza suffisso.

### Review #1062-CRM (merge 3fb32b40)

## VERDETTO: APPROVATO CON RISERVE

Review #1062 (chat CRM). Oggetto: il merge in staging di origin/main 61c650b3 (#503) nel ramo claude/nifty-galileo-3k7kbm (PR #528). HEAD e165eb9d, base comune e1388d9b. Lo sha256 del diff in staging è 06e37a13… contro HEAD e d9eb327b… contro main; worktree uguale all'indice prima della mia riga in memoria.

Ho letto CLAUDE.md (sez. 1, 5, 8, 10), le sezioni di stato_progetto toccate, la coda e le lezioni sui merge di memoria_revisore.md, e la regola 3 di reports/lavoro_parallelo.md.

**Elementi del diff esaminati**
- `scripts/telegram/installa.sh:21` — etichetta `SERVIZIO=com.gas.telegram`. Rischio: un'etichetta diversa da quella scritta nello stato (lo stesso errore del `com.gas.voce` del 19-12). Il file è uguale a origin/main (`git diff --cached --quiet`). L'etichetta coincide con `scripts/telegram/spegni.sh:10`, con `scripts/telegram/LEGGIMI.md:9` e con le righe «Pull e riavvii» e «Bot Telegram» dello stato. — ok
- `scripts/telegram/com.gas.telegram.plist:45` — percorso del log `HOME_UTENTE/Library/Logs/gas-telegram.log`. Rischio: un percorso del log diverso da quello che lo stato indica all'operatore. Uguale a main e coerente con lo stato. — ok
- `tests/test_unit_telegram_servizio.py:386` — tre righe vuote (V-3 COSMETICA del bot su adf232b4). Rischio: modifiche fatte durante il merge. Il file è uguale a main e la V-3 è riportata nella riga della #503. — ok
- `modules/telegram/bot.py:638`, `.github/workflows/ci.yml:139`, `.claude/perimetro_review.txt:40`, `.gitignore:84` — codice d'uscita 3, test nella suite della CI, `scripts/telegram/` nel perimetro, lucchetto ignorato da git. Rischio: ritocchi durante la risoluzione. Tutti i file del perimetro, più memoria e .gitignore, sono uguali a origin/main, e `git diff --cached origin/main --name-only` contiene solo file di reports/. La CI di 61c650b3 è verde (unit-suite e handoff-check success). — ok
- `reports/diff_sessione.md`, `reports/handoff.md`, `reports/ultimo_report.md`: uguali a HEAD (--ours, regola 3). — ok
- `reports/stato_progetto.md:139` — la #503 passa da «PR aperte» a «Riserve aperte». Il testo coincide parola per parola con la riga di main e in più porta il verdetto finale del bot su adf232b4 (link alla review 6420240843, V-1 BASSA systemd senza TimeoutStopSec, V-2 e V-3 COSMETICHE). Ho controllato la V-1 su `scripts/server/systemd/gas-telegram.service.in:17`: Restart=always e nessun TimeoutStopSec. La #503 è anche in «Su main» con 61c650b3. — ok
- `reports/stato_progetto.md:141` e `reports/stato_progetto.md:142` — le due copie tolte erano davvero superate. Le ha reintrodotte il merge 86c07a2c del ramo della #503 (presenti in adf232b4, assenti in e1388d9b). La copia #499/#501 ha lo stesso testo della riga rimasta tranne la frase finale («Il ramo … (aperto, PR #504) chiude» al posto di «La #504 … mergiata … ha chiuso»). Ogni voce della copia #504 «voce-sigterm-basse» è coperta dalla riga rimasta, che chiude con la #506. Le due righe rimaste hanno lo stesso sha256 di quelle di e1388d9b. — ok
- `reports/stato_progetto.md:100` — elenco delle PR aperte uguale all'API: #528, #526, #519, #518, #510, #509, #507, #413; #503 mergiata alle 00:33 UTC del 19-12. Resta una sola riga «Ultimo aggiornamento». — ok
- `reports/stato_progetto.md:255` e `reports/stato_progetto.md:261` — riavvii e servizio Telegram. Etichette `com.gas.voce.server` e `com.gas.ascolto` (`scripts/voce/installa.sh:23`), `com.gas.crm` (`scripts/crm/installa.sh:19`), `com.gas.telegram`. Ordine giusto (server voce prima di ascolto e pagina), «SUBITO» per la #515, secondo `git pull` e `installa.sh` per la #503. — ok
- `reports/bacheca.md:23` — riga nuova in cima a «Notizie». Quello che dice delle due copie è vero. — ok, salvo R-1062-3
- Dati sensibili: nessun IPv4 letterale nelle righe aggiunte; nessuna cifra, nome di broker o deal. — ok

**Finding**
- **R-1062-1 BASSA** — Il §7 dell'handoff della #503 è stato scartato con --ours, ma alcune sue riserve aperte non sono nello stato (regola 3 e R-924CRM-1):
  - bot su 909b49fd, V-1 BASSA: un SIGTERM a metà di un update lo fa riconsegnare alla ripartenza (risposta doppia);
  - bot su 909b49fd, V-2 BASSA: con getMe che fallisce a lungo il servizio riparte ogni 30 s e scrive nel log senza tetto (non è coperta da R-1018TG-4);
  - R-1019TG-1 BASSA: i 70 s del test sono scritti a mano.

  Manca anche la V-1(b) BASSA del bot su a2c83712, mai registrata da nessuna parte: sul server il codice 3 è un crollo, quindi con Restart=always e `OnFailure` (`scripts/server/systemd/gas-telegram.service.in:9`) parte un allarme fuorviante. Da aggiungere alla riga della #503.
- **R-1062-2 BASSA** — Si è persa la riga `claude/voce-tls-riprova` (#511 mergiata il 18-12, da7e0aec; #512 mergiata il 18-12, 0fe890b6), con riserve aperte: R-1032S-1 COSMETICA, verifica esterna #511 V-1 e V-3 BASSE, bot V-3/V-4 COSMETICHE, R-1033S-1 COSMETICA, errori TLS veri non verificati. L'ha tolta il merge 86c07a2c della #503; c'era sia nella base sia in HEAD, e la risoluzione a mano ha accettato la cancellazione di main. Il confronto degli identificativi base/HEAD/main contro il risultato dice che è l'unica perdita. Va rimessa in «Riserve aperte»; #511 e #512 mancano anche da «Su main» (vuoto che c'era già prima).
- **R-1062-3 COSMETICA** — La riga della bacheca non avvisa della perdita #511/#512 portata dallo stesso merge, quindi le altre chat non la ripristinano.
- **R-1062-4 COSMETICA** — Il titolo `## Su main (0cae26ae, 17-18 dicembre…)` non copre più le voci del 18 e del 19 (#524, #527, #503). C'era già prima.

**Come chiuderle**: R-1062-1..4 nel commit di fine-task, che tocca solo reports/ e quindi non serve un'altra review. Se invece ritocchi lo stato DENTRO il commit di merge, il diff in staging cambia e serve una nuova review. Tutte BASSE o COSMETICHE: non bloccano il merge autonomo esteso, ma vanno tracciate e chiuse prima del merge della #528.

**Rischio escluso**: non ho rilanciato le suite di test. L'albero del codice è identico a origin/main 61c650b3, la cui CI è verde, e il ramo non ha codice proprio. Non ho verificato il comportamento reale di launchctl sul Mac né gli esiti dei riavvii del 19-12: non si possono riprodurre qui.

**Memoria**: aggiunta in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md` la riga contatore `#1062 — 2026-12-19 — APPROVATO CON RISERVE — …` (il numero più alto prima era 1061), più una lezione. NON ho lanciato `scripts/commit_memoria_revisore.sh` perché il merge è in corso. Devi fare `git add .claude/agents/memoria_revisore.md` prima di `bash scripts/segna_review_ok.sh` e del commit di merge: dopo la review, l'unico cambiamento all'indice deve essere quella riga.

### Review #1064-CRM (merge 060e6e7e)

## VERDETTO: APPROVATO CON RISERVE

Review #1064. Oggetto: il merge staged di origin/main 621226cd (PR #519 che contiene la #518) nel ramo `claude/nifty-galileo-3k7kbm` (PR #528). Base del merge 61c650b3.
- sha256 del diff staged: 7cf1087a contro HEAD, 941275d9 contro MERGE_HEAD. Uguali prima e dopo la review; worktree = indice.
- main ricontrollato con ls-remote: è ancora 621226cd.

**Elementi esaminati**
- `gas.py:1` (e tutto il motore portato dal merge) — `git diff --cached --name-status MERGE_HEAD` dà solo reports/ e memoria. Quindi gas.py, modules/sottofondo, notte, bot, plist e i 4 test sono identici a 621226cd. Rischio: modifiche fatte durante il merge. — ok
- `modules/sottofondo/__init__.py:523` — `riprendi_al_boot` calcola la fila senza guardare la pausa (V-2 del bot su d9126b21). Rischio: finding che sparisce col merge. La riga #519 in `reports/stato_progetto.md:257` lo registra, con rimando alla V-1 su d5f92b57. — ok
- `modules/telegram/bot.py:906` — `comando_togli`, identico a main. Test rilanciati da me sul worktree (che coincide con l'indice): sottofondo + notte + telegram_voce 891 passed; `tests/test_unit_kernel.py` 1445 PASS, 0 FAIL. — ok
- `scripts/sottofondo/com.gas.sottofondo.plist:43` — `StartInterval 900`, servizio `com.gas.sottofondo`. Rischio: la riga «Pull e riavvii» (`reports/stato_progetto.md:263`) incoerente col plist. Label, installazione e unload coincidono. La riga dice di riavviare SUBITO bot e server voce (R-1041-8). Il riavvio del bot col servizio (`kickstart com.gas.telegram`) è coerente con la riga «Bot Telegram come servizio» della #503. — ok, con una nota in R-1064-4
- `scripts/sottofondo/com.gas.sottofondo.plist:22` — il plist dice «sostituisci TUO_UTENTE … poi cp»; lo stato dice «nella copia in ~/Library/LaunchAgents, non nel repo». Testo già su main. — riserva cosmetica
- `.claude/agents/memoria_revisore.md:2593` — riga #1062-CRM. L'indice è l'unione esatta dei due lati (righe del lato CRM nell'indice = righe del ramo, con la sola rinomina «#1062 → #1062-CRM» più la nota «(Rinumerata…)» in coda); l'ordine #1062, #1062-CRM, #1063 è giusto. Dentro la riga restano però R-1062-1/2/3/4, che si sovrappongono alle R-1062-1..3 della #1062 di main (riga 2587). — riserva
- Report:
  - `reports/handoff.md`, `reports/ultimo_report.md` e `reports/diff_sessione.md` sono uguali a HEAD (regola 3).
  - `reports/bacheca.md`: è main più la riga della chat CRM in cima; parola per parola cambia solo «#1062)» → «#1062-CRM)». — ok
- Stato (`reports/stato_progetto.md`), confronto fra base, HEAD, main e indice:
  - Identificativi (R-…, #NNN, SHA, review): spariscono solo #1062 e #1063 di main, con la riga «PR aperte» della #518 tolta perché mergiata.
  - (b) La #518 e la #519 sono in «Su main» (`reports/stato_progetto.md:87`). Presenti il verdetto del bot su d9126b21 (riga 257) e quello su 66241072 (riga 255). Sono coperti anche i giri prima: 0784b7bc (riga 259, con la verifica esterna issuecomment-7850940653) e d5f92b57.
  - (c) Le frasi aggiunte a #524 e #527 coincidono con le review 6419070721 e 6419741769 e con issuecomment-7856441490. La «V-1 falsa» l'ho provata sul §6 di 3053a854: c'è l'output REST, nessun errore GraphQL.
  - (e) PR aperte via API (Date di GitHub 01:01 GMT del 19-12): #528, #526, #510, #509, #507, #413. Coincide con la riga 102. Le SHA citate sono tutte `commit`.
  - Le righe doppie #499/#504 di main sono tolte e restano le versioni nuove: R-1063-1/2/3 sono di fatto chiuse.
- Punto 4: nessun IPv4 e nessuna cifra, deal o nome di broker nelle righe aggiunte. — ok

**Finding**
- **R-1064-1 BASSA** — `reports/stato_progetto.md:4`: l'intestazione «Ultimo aggiornamento» è raddoppiata. Sono 101 voci, 47 doppie: dopo la riga nuova c'è la catena di main (voci 2-51) e poi di nuovo quella del ramo (voci 2-50). Non si perde nulla, ma il fine-task deve togliere i doppioni. Unica voce del ramo che non è in main: «#503 riallineata … ; aspetta CI e il merge di M1», versione lunga di una voce che main ha già.
- **R-1064-2 BASSA** — Manca nello stato la riserva R-1062-3 COSMETICA della review #1062 fatta sul merge nella #519: nessun test porta un compito a orario vero e uno tolto con /togli fino a `buongiorno.frase` (`TOLTO` in `modules/sottofondo/__init__.py:123`).
  - È aperta: il bot su d9126b21 la elenca tra le preesistenti.
  - Il §7 dell'handoff di main dice «nello stato», ma non c'è né nello stato di main né nell'indice.
  - L'handoff di main viene scartato con --ours, quindi per la regola 3 va riportata in «Riserve aperte», nella riga #519 (257). Nome suggerito: «R-1062-3 (review #1062, merge nella #519)».
- **R-1064-3 COSMETICA** — Nella riga #1062-CRM della memoria (2593) vanno rinominati anche gli ID interni (R-1062CRM-1..4), per coerenza con lo stato (righe 141-142), dove sono già R-1062CRM-1/2. Bacheca coerente. handoff.md e ultimo_report.md (--ours) dicono ancora «review #1062» e R-1062-1..4: vanno riscritti nel fine-task.
- **R-1064-4 COSMETICA** — Testi vecchi e passi poco chiari nello stato:
  - Il titolo «## Su main (fino a 61c650b3» (riga 8) è vecchio: ora è 621226cd. Il sottotitolo «Mergiate dal 10 al 18-12» contiene merge del 19-12.
  - «Pull e riavvii» (263) mette i riavvii prima del pull e dice due volte «un altro git pull». Col Mac a e1388d9b basta un solo pull, che porta 61c650b3 e 621226cd; riavviare server voce e ascolto prima del pull costringe a rifarli.
  - L'aggiornamento del servizio («nuova copia») non ricorda di sostituire di nuovo TUO_UTENTE. Testo preso da main.
  - Nel riepilogo per l'operatore conviene la sequenza: un `git pull`, poi server voce, ascolto, CRM, `installa.sh` del bot Telegram, poi il servizio `com.gas.sottofondo`.

**Cosa NON ho verificato**
- Comportamento vero sul Mac (launchd, ordine dei riavvii, log con TUO_UTENTE non sostituito): non riproducibile qui.
- La CI della 621226cd non l'ho letta. L'hook del gate di review ha bloccato la query in sola lettura (`gh api …/commits/…/check-runs`), probabilmente perché il testo contiene «commit»; non ho cercato altre strade.
- La suite pytest completa non l'ho rilanciata: solo le 3 suite dei file toccati più il kernel.
- Le righe del lato CRM già approvate nella #1062-CRM non le ho rifatte da capo.

**Memoria**
- Riga contatore #1064 e una lezione aggiunte in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md`, nel worktree e NON in staging. `commit_memoria_revisore.sh` NON lanciato: col merge in corso chiuderebbe un merge a metà.
- Ordine per te: `git add .claude/agents/memoria_revisore.md`, poi `bash scripts/segna_review_ok.sh`, poi il commit del merge. Il diff staged revisionato resta 7cf1087a più queste 2 righe di memoria.
- Prima del merge della PR #528 vanno tracciate nello stato (o corrette nel fine-task) R-1064-1 e R-1064-2, BASSE, e R-1064-3/4, COSMETICHE.

### Review #1066-CRM (merge a6d630f9)

## VERDETTO: APPROVATO CON RISERVE

Review #1066: merge di origin/main ff2cf804 (PR #507), già messo in staging, nel ramo `claude/nifty-galileo-3k7kbm` (PR #528). HEAD 80dca120, base 621226cd. SHA-256 del diff staged prima della mia riga in memoria: e3cff7c1 contro HEAD, 2b64a358 contro MERGE_HEAD. Il worktree coincide con l'indice.

Letture fatte prima della review: CLAUDE.md (§5, §8, §10), reports/stato_progetto.md (mirato), .claude/agents/memoria_revisore.md (intestazione, coda e lezioni del 18-19 dicembre sui merge di stato e memoria).

**Elementi del diff esaminati**
- `clients/voice/sessione_voce.py:71` — `APRI_TOTALE_S = 15.0`, il tetto dell'apertura che arriva con la #507. Rischio esaminato: nel merge il file diverge da main o resta il vecchio tetto da 10 s. Esito: ok. Il blob è identico a MERGE_HEAD, come gli altri 5 file del perimetro (`ascolto.py`, `browser_server.py`, `gas-telegram.service.in`, `test_unit_server.py`, `test_unit_voice_server.py`). `git diff --cached --name-only origin/main` dà solo reports/ e la memoria.
- `scripts/server/systemd/gas-telegram.service.in:21` — `TimeoutStopSec=120`, con `SuccessExitStatus=3` alla riga 24. Il controllo è in `tests/test_unit_server.py:108`. Rischio esaminato: la unit è incoerente col codice 3 della #503 o non è coperta dai test. Esito: ok. Ho rilanciato test_unit_server e test_unit_voice_server sull'albero del merge: 387 passed, 2 skipped. La CI di ff2cf804 (unit-suite, handoff-check) è verde.
- `reports/stato_progetto.md:266` — riga «Pull e riavvii». Rischio esaminato: istruzioni all'operatore incoerenti. Esito: riserva (R-1066-1). C'è un solo pull, il passo (1). Il passo (2) dà SUBITO il server voce, poi ascolto, pagina e CRM. Il passo (3) dice «SUBITO anche il bot Telegram». Nell'ordine dei passi però il bot arriva dopo ascolto, pagina e CRM. La V-1 del bot sulla #528 (su 80dca120) chiedeva il bot «subito dopo il server voce», e la tua descrizione (server, poi bot, poi ascolto e pagina) non coincide col testo.
- `reports/stato_progetto.md:139` — riga «#507 (mergiata il 19-12, ff2cf804)» in «Riserve aperte». Rischio esaminato: riserve perse dal verdetto finale del bot o dal §7 dell'handoff della #507 scartato con --ours. Esito: ok, salvo R-1066-2.
  - Il verdetto del bot su ae6da342 (pullrequestreview-6420517413) è riportato con V-1 BASSA, V-2, V-3 e V-4 COSMETICHE, confrontate col testo integrale.
  - Le voci del §7 sono tutte presenti: R-1027S-1/2/3, R-1028S-1, R-1029S-1/2, R-1031S-1/2, V-2 BASSA atexit da Python 3.12, verifica esterna su f5f328e1 V-1..V-4, secondo passaggio di M1, R-1037Sm-1 e R-1038Sm-1/2 corrette.
  - Il giro del bot su d2a67fa4 ha due COSMETICHE: una è chiusa nel §7 di ae6da342, l'altra è superata dalla V-4 finale.
- `reports/stato_progetto.md:148` — unica riga #504 rimasta (la versione «La #506 … chiude», identica a quella di base e di HEAD). Rischio esaminato: cancellare una riga con contenuto vivo. Esito: ok.
  - La copia tolta («Il ramo `claude/voce-sigterm-basse` chiude») non c'è in base: è entrata con la #507 ed è la V-3 del bot.
  - La copia «fetta `claude/voce-sigterm-basse`» e le righe brevi #524/#523/#522 del lato main sono versioni di base, già sostituite in HEAD dalle righe in «Riserve aperte» (righe 140-142 e 254).
  - Controlli sugli identificativi (R-…, #NNN, SHA, review): nessuno di HEAD o di main manca nel risultato (`comm -23` vuoto). Le uniche righe del solo main tolte sono l'intestazione (fusa), la riga #507 (riscritta) e quella terza copia.
  - Nessuna voce doppia (`cut -c1-40 | uniq -d` vuoto), nessuna riga vuota doppia, nessun marcatore di conflitto, intestazione senza voci doppie.
- `reports/stato_progetto.md:103` — elenco delle PR aperte. Coincide con l'API: #528, #526, #510, #509, #413. Esito: ok.
- Memoria e bacheca. Esito: ok.
  - Memoria: base 2594 righe + 4 del ramo (#1062-CRM, #1064 con le lezioni) + 11 di main (#1027-S..#1031-S, #1037-S-merge, #1038-S-merge) = 2609. Tutte le righe di HEAD e di main sono presenti, nessuna è nuova. La #1063 compare una volta (era già in base). Gli unici doppioni sono preesistenti: #746, #747 e una lezione del 10-11.
  - Bacheca: unione esatta, con la riga della chat CRM del 19-12 in cima. handoff, ultimo_report e diff_sessione sono uguali a HEAD.
- Dati: nessun IPv4 letterale nelle righe aggiunte e nessun dato di deal, cifre o broker.

**Riserve**
- R-1066-1 BASSA: in «Pull e riavvii» il bot va spostato nel passo (2), subito dopo il server voce, prima di ascolto, pagina e CRM. È un'istruzione operativa, va corretta prima che l'operatore faccia il pull.
- R-1066-2 COSMETICA: nella riga #507 dello stato R-1028S-2 compare ancora come «BASSA preesistente» senza «chiusa in abf3ad5a», mentre il §7 della #507 la dà chiusa.

**Note, non riserve**
- La V-1 BASSA del bot su ae6da342 (tetto «10 s» nella riga #506, `reports/stato_progetto.md:147`) è registrata come aperta. Correggerla ora la chiuderebbe con poco sforzo.
- La #509 è nell'elenco delle aperte ma non ha una voce sua: era già così in HEAD.
- Il numero #1064 è usato sia dalla chat CRM sia dal ramo della #526, che ha anche #1065. Quando la #526 verrà mergiata ci saranno due righe #1064: conviene una riga in bacheca.

**Cosa NON ho verificato**
- Suite del kernel (1445) e test fuori da server e voice_server: non li ho rilanciati. I file del motore sono identici a main, dove la unit-suite di ff2cf804 è verde.
- Comportamento sul Mac (launchd, segnali, ordine reale dei riavvii) e unit su una VPS vera: non riproducibili qui.
- Fatti sul Mac: affermazioni basate sull'output incollato dall'operatore.

**Memoria**
- Ho aggiunto in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md` la riga `#1066 — 2026-12-19 — APPROVATO CON RISERVE — …` e una lezione sul numero libero da cercare anche nei rami remoti. Ho usato #1066 e non #1065 perché #1064 e #1065 sono già usati su `origin/claude/voce-tetto-consumo`.
- Le due righe NON sono in staging, come chiesto.
- Non ho lanciato `scripts/commit_memoria_revisore.sh`: col merge in corso committerebbe il merge a metà (lezione del 19-12). Le righe entrano col commit del merge che fai tu.

### Review #1067 (merge 16f7779c)

## VERDETTO: APPROVATO CON RISERVE

Ho controllato il merge staged di origin/main 4207fd6c (#526 tetto di consumo della voce; porta anche la #509, daaad1a9) in `claude/nifty-galileo-3k7kbm` 44019933 (PR #528). Base ff2cf804. Lo sha256 del diff staged è ed347a0d contro HEAD e 0dc8e882 contro MERGE_HEAD. Il working tree coincide con l'indice.

### Elementi del diff esaminati
- `modules/voice/tetto.py:98`: azzera il conto quando cambia il giorno (#526). Rischio: un ramo di soli documenti porta una versione diversa da main di un file del motore. Il file è identico a origin/main, e lo sono anche gli altri 8 del perimetro: tts, stt, server, tempi, `modules/gate/gate.py`, `tests/conftest.py`, `.github/workflows/ci.yml`, `.gitignore`. `git diff --cached --name-only origin/main` mostra solo 5 file di reports/ più la memoria. Test tempi+tts+stt+gate: 1130 passati. Esito: ok.
- `tests/conftest.py:44`: fixture autouse che punta `GAS_VOCE_USO_FILE` a una cartella finta. Rischio: le suite consumano il conto vero del Mac. È identica a main. Esito: ok.
- `.claude/agents/memoria_revisore.md:2618` e `.claude/agents/memoria_revisore.md:2622`: le nostre righe rinominate in #1064-CRM e #1066-CRM. Rischio: righe perse o doppie. Il confronto per multinsieme dà base 2605 + 6 righe del ramo + 20 di main = 2631. L'unica differenza sono queste due righe, con gli id R-1064CRM-n e R-1066CRM-n e la nota «Rinumerata» in coda. Nessun numero doppio nuovo. Il primo numero libero è #1067: l'ho cercato su tutti i rami remoti (le sotto-chat usano il suffisso -S). Esito: ok.
- `reports/stato_progetto.md:140` e `reports/stato_progetto.md:147`: righe di #526 e #509 in «Riserve aperte». Ho confrontato gli identificativi di base, HEAD, main e indice:
  - Da HEAD non si perde niente: R-1064-1/2/4 e R-1066-1/2 del CRM sono diventati -CRM nelle righe #507, #519, nell'intestazione e in «Pull e riavvii».
  - Da main mancano solo #395, #443, #459 e tre SHA della catena dell'intestazione: è voluto.
  - Le righe di main tolte (#518/#519, #507 due volte, #506, #511/#512, #526 aperta, #509, «#528 di un'altra chat», «Pull e riavvii») non perdono nessun identificativo.
  - I verdetti finali del bot, verificati via API, coincidono: #509 su 6dccdb92 (https://github.com/Gasss23/Gas/pull/509#pullrequestreview-6420639571) con V-1 COSMETICA e V-2 BASSA; #526 su acf06eac (https://github.com/Gasss23/Gas/pull/526#pullrequestreview-6420768910) con V-1 BASSA.
  - Il §7 della #509 su 6dccdb92 è coperto. Nessuna voce doppia.
  - Esito: riserva R-1067-1.
- `reports/stato_progetto.md:269`: riga «Pull e riavvii». Contiene #509 e #526, e il server voce, poi il bot Telegram, si riavviano subito al passo 2. Esito: ok, con una nota (R-1067-3).
- Elenco delle PR aperte: coincide con l'API (#529, #528, #510, #413). Bacheca: rispetto a main ci sono solo le due righe CRM, con quella sui numeri ritoccata in modo coerente con la memoria. handoff, ultimo_report e diff_sessione sono uguali a HEAD, la roadmap è uguale a main. Nessun IPv4 e nessun dato di deal, cifre o broker. Esito: ok.
- Contesto, `modules/telegram/bot.py:266`: anche il bot Telegram importa stt (e tts e server più sotto), quindi gira codice che la #526 cambia. Esito: R-1067-3.

### Riserve
- **R-1067-1 BASSA**: la riserva V-3 BASSA della verifica esterna sulla #526 (issuecomment-7855961048) manca nella riga #526 dello stato. Mancava già su main. Dice che `clients/voice/probe/probe_apis.py` chiama Groq ed ElevenLabs senza passare dal tetto. Stava solo nel §7 dell'handoff di main, scartato con --ours: dopo il fine-task resterebbe solo in git. Va aggiunta alla riga di `reports/stato_progetto.md:140`.
- **R-1067-2 COSMETICA**: anche R-1064-2 della #526 era solo in quel §7. Parla del commento «Bot Telegram: lucchetto» in `.gitignore:83`, che sta sopra `.gas_voce_buongiorno*` e non lo descrive. I doppioni e l'intestazione, citati nella stessa riserva, nell'indice sono già risolti.
- **R-1067-3 COSMETICA**: `reports/stato_progetto.md:269` dice che #509 e #526 cambiano «il server voce», ma cambiano anche il codice che gira nel bot Telegram. Il riavvio del bot c'è già al passo 2, quindi all'operatore non manca nessuna azione. Inoltre `reports/stato_progetto.md:279` dice «dopo il merge del ramo `claude/voce-tempi`», ma la #509 è già mergiata.
- Promemoria per il fine-task: l'handoff e il diff_sessione di HEAD citano ancora le review del CRM come #1064, #1066 e R-1064-n. Nella riscrittura vanno usati i nomi -CRM.

### Cosa non ho verificato
- L'esito di unit-suite su 4207fd6c: al momento della review era ancora in corso. Su acf06eac la CI è verde e ho rilanciato in locale solo le suite voce e gate, non quella del kernel né le altre. I file del motore però sono identici a main.
- Il comportamento sul Mac (riavvii, tetto vero col `.env` caricato da launchd): non si può riprodurre qui.

### Memoria
- La riga #1067 e una lezione (confrontare ogni voce del §7 dell'handoff scartato con --ours) sono in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md`, solo nel working tree, fuori dall'indice.
- `bash scripts/commit_memoria_revisore.sh` è uscito con 0 senza committare: git rifiuta il commit parziale durante un merge, e lo script l'ha scritto come warning in gas_debug.log. HEAD resta 44019933 e il merge è ancora in corso. La riga va aggiunta col commit del merge.

## §5 DELTA TEST DEL MOTORE

Nessuna modifica a gas.py/tests/ da parte del ramo; i merge portano codice e test identici a main. Rilanciati dalle review: #1064-CRM sottofondo + notte + telegram_voce 891 passed e `tests/test_unit_kernel.py` 1445 PASS, 0 FAIL; #1066-CRM `tests/test_unit_server.py` e `tests/test_unit_voice_server.py` 387 passed, 2 skipped; #1067 tempi + tts + stt + gate 1130 passed.

## §6 STATO CI

Run del branch `claude/nifty-galileo-3k7kbm` alla scrittura (`gh api …/actions/runs?branch=claude/nifty-galileo-3k7kbm`, senza i giri annullati):

```
50416409484 CI 47e00cd9 completed success
50416491394 CI d5f3a58b completed success
50416512869 verifica-bot d5f3a58b completed success
50418277034 CI e165eb9d completed success
50418279874 verifica-bot e165eb9d completed success
50420921307 CI f5ebfbd9 completed success
50420924122 verifica-bot f5ebfbd9 completed success
50423300272 CI 80dca120 completed success
50423302476 verifica-bot 80dca120 completed success
50426313682 CI 44019933 completed success
50426316094 verifica-bot 44019933 completed success
```

Mappatura commit→run (verdetti del bot sulla PR #528, tutti APPROVATO CON RISERVE):
- 47e00cd9: CI success (push prima dell'apertura della PR).
- d5f3a58b: CI e verifica-bot success (pullrequestreview-6420180954).
- e165eb9d: CI e verifica-bot success (pullrequestreview-6420304536).
- f5ebfbd9: CI e verifica-bot success (pullrequestreview-6420448624).
- 80dca120: CI e verifica-bot success (pullrequestreview-6420570076).
- 44019933: CI e verifica-bot success (pullrequestreview-6420729643).
- 3fb32b40, 060e6e7e, a6d630f9, c60dd0ff, 16f7779c: pushati insieme al commit di fine-task che li segue, nessuna run propria.
- Commit di fine-task con questo handoff: run non ancora disponibile alla scrittura dell'handoff.

## §7 RISERVE APERTE

- Bot sulla #528, tutte chiuse: su d5f3a58b V-1/V-2 BASSE (in e165eb9d); su e165eb9d V-1 BASSA e V-2 COSMETICA (nel merge 3fb32b40); su f5ebfbd9 V-1 BASSA e V-2 COSMETICA (in 80dca120); su 80dca120 V-1 BASSA (in c60dd0ff) e V-2 COSMETICA (descrizione della PR aggiornata); su 44019933 V-1 BASSA (conflitto con main, chiuso dal merge 16f7779c) e V-2 COSMETICA (intestazione senza la #507, corretta qui).
- Review, tutte chiuse: R-1062CRM-1..4 (in f5ebfbd9), R-1064CRM-1..4 (in 80dca120), R-1066CRM-1/2 (in c60dd0ff), R-1067-1 BASSA e R-1067-2/3 COSMETICHE (riserve del §7 della #526 portate nello stato, «Pull e riavvii» e riga dei tempi della voce: in questo commit).
- Bot sulla #500 su 47edb0e0: V-2 COSMETICA (log di sessione della #500 superati), registrata nello stato.
- Dalla #493 (nello stato): V-2 COSMETICA, stato oltre le 100 righe: pulizia verso `reports/stato_storico.md` ancora da fare (l'intestazione è stata accorciata).

# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-24/26 — riga di CLAUDE.md §3 per la chat CRM (decisione 41), stato dopo il merge della #557, rischio della C accettato e precauzioni sul Mac, main unito nel ramo (chat CRM, solo documenti)

---

## §0 DECISIONI UMANE RICHIESTE

1. **Merge di questa PR**: tocca CLAUDE.md (macchina del bot), quindi il bot lascia decidere l'operatore (decisione 41: la riga l'ha già approvata il 24-12, «va bene assicurati che sia la scelta migliore e la più efficiente»).
2. **Controllo dell'esperto** sulla frase del testo 3 (decisione 39), **backup delle chat di WhatsApp** sull'iPhone, **permesso Accessibilità** e prova `invio-prova`: mancano per accendere la C (il rischio è accettato dal 26-12, decisione 42).
3. **Dati per il CRM**: il CRM del Mac è vuoto (0 clienti, 0 servizi): l'operatore manda servizi, clienti col telefono, servizio e risultato del mese; la chat CRM li carica col consenso (decisione 43).
4. **`--attendi` sì o no**; **Tailscale** solo se vuole il CRM dal telefono.

---

## §1 SCOPE & ESITO FETTE

- **Fetta 1 — Riga di CLAUDE.md §3** (decisione 41): eccezione per la chat CRM con rimando alla regola 6 di `reports/lavoro_parallelo.md`: `FATTA` (merge all'operatore).
- **Fetta 2 — Stato dopo la #557**: #557 in «Su main», Mac a ea95cc08 (pull e riavvio del CRM fatti dalla chat CRM), riserve di bot e verifica esterna sulla #557 tracciate, bacheca: `FATTA`.
- **Fetta 3 — Rischio della C accettato (26-12)**: decisioni 42-44 (accettazione con precauzioni, consenso dei clienti, resa dei testi da costruire); nel `.env` del Mac numero di prova e rodaggio prudente (5 messaggi ogni 24 ore, pausa 2-5 minuti, ore 10-19), CRM riavviato e impostazioni lette; invio ancora spento: `FATTA`.
- **Fetta 4 — Note del bot sulla #558**: V-1 BASSA (stato e bacheca ora nominano la #558 e la chiusura della riserva della #550): `FATTA`; V-2 COSMETICA (la riga di CLAUDE.md non nomina la «decisione 41», solo la data della decisione: la descrizione ora lo dice): `FATTA`.
- **Fetta 4b — Note del bot sulla #558 su 0404da81**: V-1 BASSA (copia del `.env` sul Mac, seconda copia in chiaro dei segreti: tolta dopo aver controllato che il `.env` avesse solo righe in più) e V-2 COSMETICA (frase vecchia nella riserva della #550: tolta): `FATTA`.
- **Fetta 5 — Main unito nel ramo (bot su bf5f000b)**: V-1 BASSA (conflitto con main dopo #542 e #555): merge di main 18645e35, conflitti solo nei 4 report risolti con la regola 3 di `reports/lavoro_parallelo.md`, codice di main identico, review di merge #1104-CRM APPROVATO CON RISERVE; V-2 BASSA (regola 6 ancora «PR a parte»): regola 6 aggiornata; riserve R-1104CRM-1..4 chiuse nei report (PR mergiate tolte da «PR aperte», azioni sul Mac per M1, note tarde della #542, handoff rifatto); V-3 COSMETICA (stato oltre le 100 righe): resta come nota: `FATTA`.
- **Fetta 6 — Secondo merge di main (bot su 6f086074)**: V-1 BASSA (di nuovo in conflitto per la #544 di M1, mergiata alle 16:43): merge di main f02bf36f con la regola 3, blocco della #544 spostato da «PR aperte» alle riserve con l'esito del bot sulla sua testa, review di merge #1105-CRM; V-2 COSMETICA (lunghezza dello stato): nota: `FATTA`.
- **Fetta 7 — Terzo merge di main (bot su 1c2d3625)**: merge di main 11b29f8c (#556 delle trascrizioni) con la regola 3, riga della #556 spostata da «PR aperte» alle riserve con l'esito del bot sulla sua testa, review di merge #1106-CRM; V-1 COSMETICA del bot (ordine delle fette, giro su 0404da81 senza voce): corretta; V-2 COSMETICA (lunghezza dello stato): nota: `FATTA`.

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |   7 ++++++
 CLAUDE.md                          |   2 +-
 reports/bacheca.md                 |   4 ++++
 reports/crm/decisioni.md           |   3 +++
 reports/diff_sessione.md           |  17 +++++++-------
 reports/handoff.md                 | n/d
 reports/lavoro_parallelo.md        |   2 +-
 reports/stato_progetto.md          |  73 ++++++++++++++++++++++++++++++--------------------------
 reports/ultimo_report.md           |  36 ++++++++++++++++++++--------
```

NB: regola «n/d» — il conteggio di `reports/handoff.md` non è misurabile al momento della scrittura; riga di totale tolta. Base: 11b29f8c (main dopo il merge della #556, unito nel ramo il 27-12).

## §3 GIT LOG --ONELINE (sessione)

```
205dac9b chore(revisore): memoria review #1106 — APPROVATO CON RISERVE
e35dc3b4 merge: main (11b29f8c, #556 delle trascrizioni) nel ramo della #558
e8b3dfa8 chore(revisore): memoria review #1105 — APPROVATO CON RISERVE
f383d11a merge: main (f02bf36f, #544 della gabbia) nel ramo della #558
5f3edc0f chore(revisore): memoria review #1104 — APPROVATO CON RISERVE
ddf6b0d8 merge: main (18645e35, #542 e #555 delle chat voce) nel ramo della #558
```

NB: i commit di fine-task non compaiono in questo log: be5a0bf0 (fine-task del 24-12, prima testa della #558), 0404da81, bf5f000b, 6f086074 e 1c2d3625 (fine-task del 26-12, dalla seconda alla quinta testa) e quello che contiene questo file, per costruzione. Restano i tre merge di main (che portano da main, identici, codice e test della voce, della gabbia e delle trascrizioni) e i commit della memoria del revisore.

## §4 VERDETTO DEL REVISORE (per commit motore)

Il diff della PR rispetto a main tocca solo `CLAUDE.md` e file in `reports/` (fuori dal perimetro). I soli commit il cui diff staged toccava il perimetro sono i tre merge di main (codice della voce, della gabbia e delle trascrizioni, identico a main): review di merge #1104-CRM, #1105-CRM e #1106-CRM, verdetti integrali qui sotto.

### Review di merge #1104-CRM (primo merge di main, 18645e35)

## VERDETTO: APPROVATO CON RISERVE

Review #1104-CRM (chat CRM, PR #558): merge in corso di origin/main 18645e35 (#542 voce V1 fetta 1, #555 ascolto affidabile) nel ramo claude/nifty-galileo-3k7kbm (HEAD bf5f000b, merge-base ea95cc08).
- Diff staged contro HEAD: 11 file, +1397/−22.
- sha256 2ae33204a53a5800ffcd47478d9073fdd87295093ab91fec840b7c45c88d4dd2 (scripts/hash_diff_staged.sh), misurato prima di scrivere la memoria e rimisurato dopo: invariato.
- main non si è mosso durante la review (ls-remote: 18645e35).

Letture fatte: CLAUDE.md sez. 5, reports/stato_progetto.md (mirato), lezioni della memoria sui merge (regola 3, R-924CRM-1, unione esatta, «PR aperte» dei rami appena mergiati, niente commit della memoria a merge in corso).

**Cosa ho verificato**
1. **Il codice di main entra identico.** `git diff --cached origin/main` tocca solo CLAUDE.md, reports/bacheca.md, reports/crm/decisioni.md, reports/diff_sessione.md, reports/handoff.md, reports/stato_progetto.md e reports/ultimo_report.md: sono esattamente i file base→HEAD della PR #558. Ho controllato uno per uno i 10 file arrivati da main (codice, test, roadmap, LEGGIMI, memoria): ognuno è uguale a main nell'indice e il ramo non li ha mai toccati.
2. **I test valgono per questo albero.** L'albero di 18645e35 è uguale a quello di 7cb18c00, la testa della #555, che contiene già il merge della #542. Su quello SHA unit-suite e handoff-check sono success. Il ramo aggiunge solo file .md.
3. **File toccati solo dal ramo** (CLAUDE.md, bacheca, crm/decisioni): l'indice è uguale a HEAD e main è uguale alla base, quindi nulla di main è perso.
4. **Log di sessione** (handoff, ultimo_report, diff_sessione): sono quelli di HEAD, come vuole la regola 3. Ho confrontato i §0 e §7 scartati (handoff di main, cioè della #555, e handoff della #542 al commit 086458a1) con lo stato:
   - le riserve della #542 sono nella riga reports/stato_progetto.md:130;
   - quelle della #555 sono nella riga reports/stato_progetto.md:129;
   - mancano le azioni dei due §0 punto 3 (vedi R-1104CRM-2).
5. **stato_progetto è un'unione esatta.**
   - indice − main = base→HEAD (le righe del ramo, più la riga nuova #542/#555 in reports/stato_progetto.md:114);
   - indice − HEAD = base→main (riga Priorità V1-V5 in reports/stato_progetto.md:5, tre righe in «PR aperte»), meno la seconda «Ultimo aggiornamento» vecchia di main («2026-12-24 notte»). Quella riga è contenuta per intero, carattere per carattere, come voce «prima:» di reports/stato_progetto.md:4;
   - nessun identificativo perso (R-…, #NNN, SHA a 8 di base, HEAD e main: comm vuoto);
   - nessuna voce doppia per numero di PR, una sola «Ultimo aggiornamento», 356 righe (351 di HEAD + 5);
   - ls-files -u vuoto, nessun marcatore, worktree uguale all'indice.
6. **Spazi finali.** `--check` trova un solo spazio finale, in reports/stato_progetto.md:130. È nella riga di main, identica, quindi non l'ha introdotto la risoluzione.

**Elementi del diff esaminati**
- gas.py:2810 — segna la risposta del seguito con CHIAVE_DETTO_A_VOCE (`self.history[-1][...] = True`).
  - Rischio: slicing della storia (Wall of Shame) e chiave che arriva ai provider.
  - Esito: ok. È l'accesso a un elemento, non un taglio della finestra; la chiave sta in _SEGNI_INTERNI (gas.py:1559) e viene tolta prima dei provider; blob uguale a main.
- modules/voice/server.py:207 — regex _CHIEDE_AVANZAMENTO, quella della risposta fissa a «a che punto sei?».
  - Rischio: riserve della #542 su questa regex perse nel merge.
  - Esito: riserva. R-1058S-1/2 sono nello stato, ma la V-1 della verifica esterna su e2cd717b non è in nessun file (R-1104CRM-3).
- modules/sottofondo/__init__.py:1867 — la frase detta a voce «da {minuti} minuti».
  - Rischio: note del bot e della verifica esterna perse.
  - Esito: riserva. Il codice produce ancora «da 1 minuti». «il 0/8/80 per cento» è in reports/stato_progetto.md:130, «1 minuti» non è in nessun file di main né dell'indice (R-1104CRM-3).
- clients/voice/ascolto.py:88 — docstring «prima che il tasto sia pronto… il segnale ferma».
  - Rischio: V-1 del bot #555 su 7cb18c00 persa.
  - Esito: ok, è portata in reports/stato_progetto.md:129.
- CLAUDE.md:30 (contesto, file del ramo) — riga della chat CRM nella regola «Comandi sul Mac».
  - Rischio: sovrascritta da main.
  - Esito: ok. Blob dell'indice uguale a HEAD; main non tocca CLAUDE.md dalla base.

**Esito del bot sull'ultima testa di ogni PR (regola R-924CRM-1)**
- **#542**, testa 28caba34, APPROVATO CON RISERVE, verifica-bot success (pullrequestreview-6511899848):
  - V-1 BASSA (seconda intestazione vecchia + riga «#554 … aspetta»): l'intestazione è chiusa da questo merge; la riga #554 MANCA da togliere, è ancora in reports/stato_progetto.md:131 (R-1104CRM-1).
  - V-2 BASSA: la parte sull'handoff decade (handoff scartato); «da 1 minuti» MANCA (R-1104CRM-3).
  - V-3 COSMETICA: «0/8/80» c'è in reports/stato_progetto.md:130; «1 minuti» MANCA.
- **#555**, testa 7cb18c00, APPROVATO CON RISERVE, neutral (pullrequestreview-6515690700):
  - V-1, V-2 e V-3 BASSE: presenti in reports/stato_progetto.md:129, stesso contenuto della verifica esterna su 62d12095 (issuecomment-8040912040).
  - V-4 COSMETICA (handoff): decade.
- **#558** (questa PR), testa bf5f000b, APPROVATO CON RISERVE, neutral (pullrequestreview-6515681776):
  - V-1 BASSA (conflitto): chiusa da questo merge.
  - V-2 BASSA: MANCA. reports/lavoro_parallelo.md:29 dice ancora «va in una PR a parte».
  - V-3 COSMETICA: MANCA. Lo stato è a 356 righe contro le circa 100 previste.

**Riserve** (tutte BASSE; si chiudono nel commit dei report del fine-task, che tocca solo reports/, è fuori dal perimetro e quindi non chiede una nuova review)
- **R-1104CRM-1 BASSA** — Dopo il merge, «PR aperte» dice aperte PR già mergiate:
  - la riga del ramo voce-ascolto-affidabile (#555, reports/stato_progetto.md:129);
  - la riga del ramo voce-v1-progetto (#542, reports/stato_progetto.md:130);
  - «#554 … aspetta il verdetto del bot» (reports/stato_progetto.md:131): la #554 è mergiata in c22b2f40; è la metà non fatta della V-1 del bot #542;
  - «#542: aperta su GitHub» (reports/stato_progetto.md:132): per l'API è mergiata il 2026-12-26T16:16:12Z.

  Correzione: togliere le righe #554 e «#542: aperta». Spostare le due righe delle chat voce fuori da «PR aperte», sotto «Su main» o in «Riserve aperte», senza perdere le loro riserve BASSE aperte. Nella riga reports/stato_progetto.md:114 aggiungere l'esito del bot sulla testa: #542 28caba34 success, #555 7cb18c00 neutral.
- **R-1104CRM-2 BASSA** — Le azioni «dopo il merge, sul Mac» dei due handoff scartati mancano in «Da fare sul Mac» (reports/stato_progetto.md:304):
  - #555 §0.3: pull, riavvio di com.gas.ascolto, scorciatoia SIGUSR1 in Comandi rapidi;
  - #542 §0.3: pull, riavvio del server voce e del bot Telegram.

  Ho controllato sul Mac: `git -C ~/Gas rev-parse HEAD` dà ea95cc08, coerente con reports/stato_progetto.md:115. Pull e riavvii spettano a M1, ma la voce va scritta; M1 valuti anche com.gas.sottofondo, perché la #542 cambia modules/sottofondo/__init__.py.
- **R-1104CRM-3 BASSA** — Note tarde della #542 che non sono in nessun file:
  - verifica esterna su e2cd717b (issuecomment-7969433399), V-1: «a che punto sei adesso?», «…ora?», «…, Gas?», «…con il compito di prima?» vanno al cervello, che non ha lo stato dei compiti; V-4 COSMETICA;
  - bot su b8fd7406 e 28caba34, V-2/V-3: «da 1 minuti», «da 0 minuti».

  Correzione: aggiungerle alla riga della #542.
- **R-1104CRM-4 BASSA** (fine-task) — V-2 e V-3 del bot sulla #558 non sono tracciate. Inoltre l'handoff tenuto dal ramo dichiara «Base: ea95cc08» (reports/handoff.md:37): dopo il merge la base è 18645e35 e i conteggi cambiano (diff_sessione 15→13, stato_progetto 13→15, ultimo_report 36→55). Vanno rifatti §2, §3 e diff_sessione.

**Cosa NON ho verificato**
- Codice di #542/#555 non riletto riga per riga: entra con blob identico a main, già approvato dalle review #1047-S…#1070-S e testato dalla CI su 7cb18c00, che ha lo stesso albero. Per lo stesso motivo non ho rilanciato le suite in locale.
- Comportamento sul Mac (ascolto, SIGUSR1 da launchd, voce V1): l'unico fatto controllato sul Mac è la HEAD di ~/Gas.
- Le decisioni dell'operatore citate: stanno nella chat, che non posso leggere.

---
Note per l'agente principale (fuori dal verdetto):
1. **Memoria non committata.** In /home/user/Gas/.claude/agents/memoria_revisore.md ho aggiunto in coda, con lo strumento di modifica, la riga #1104-CRM e una lezione. NON l'ho messa nell'indice e NON ho lanciato scripts/commit_memoria_revisore.sh: con il merge in corso il commit `-o` o verrebbe rifiutato o chiuderebbe il merge a metà. Se vuoi la memoria nel commit di merge, fai `git add` del file PRIMA di `bash scripts/segna_review_ok.sh`: il marcatore prende lo SHA dell'indice in quel momento, che non sarà più 2ae33204… (cambia solo per il file della memoria). Altrimenti committala dopo il merge con lo script.
2. **Numero della review.** #1104-G esiste già su un altro ramo: ho tenuto #1104-CRM e le riserve si chiamano R-1104CRM-n.
3. **Citazioni per il gate B.** Dopo il merge la base diventa 18645e35 e il diff del ramo è fuori perimetro (CLAUDE.md + reports/). Il gate B allora non chiede il minimo di citazioni, ma verifica che ogni path:riga esista a HEAD: le citazioni sopra esistono tutte nell'indice.
4. **Correzioni nel fine-task.** Togliere 2 righe dallo stato non invalida le citazioni (la più alta è reports/stato_progetto.md:304).

### Review di merge #1105-CRM (secondo merge di main, f02bf36f)

## VERDETTO: APPROVATO CON RISERVE

Review di merge #1105-CRM. È il merge in corso di origin/main f02bf36f (la #544, gabbia dei comandi sul Mac, fetta 2a) nel ramo `claude/nifty-galileo-3k7kbm` della PR #558. HEAD 6f086074, base 18645e35. Diff staged rispetto a HEAD: 13 file, +1598/−16, sha256 `6dfd0d1e057205f5b65184eabf2fb2f4d8deaeeae18539e1000102ce0c76e714` (`scripts/hash_diff_staged.sh`), uguale a inizio e fine review e dopo la mia riga di memoria. Main e ramo non si sono mossi durante la review (ls-remote: main f02bf36f, ramo 6f086074).

**I controlli chiesti**

1. `git diff --cached origin/main` tocca solo i 9 file della PR #558: `.claude/agents/memoria_revisore.md` (le sole 2 righe #1104), CLAUDE.md, reports/bacheca.md, reports/crm/decisioni.md, reports/lavoro_parallelo.md, reports/stato_progetto.md e i 3 log di sessione. Nessun file di codice.
2. Confronto file per file fra indice, HEAD, MERGE_HEAD e base:
   - codice, CI, perimetro, .gitignore, roadmap e proposta_comandi_mac sono il blob di MERGE_HEAD (lato ramo = base). `git diff --cached --quiet MERGE_HEAD` su gas.py, modules, scripts, tests, .github, perimetro e .gitignore dà esito OK;
   - CLAUDE.md, bacheca, crm/decisioni e lavoro_parallelo sono il blob di HEAD (main = base);
   - handoff, ultimo_report e diff_sessione sono il blob di HEAD (regola 3);
   - la memoria è main più le 2 righe #1104, senza righe perse;
   - `ls-files -u` è vuoto, il worktree è uguale all'indice (prima della mia riga di memoria), `--check` è pulito.
3. Stato, confronto per righe (multiinsieme) e per identificativi con `git show origin/main:reports/stato_progetto.md`:
   - le uniche righe di main che mancano nell'indice sono le tre intestazioni, il titolo del blocco #544, la riga «Requisiti…» e righe di base che il ramo aveva già cambiato nella #1104 (Su main, Sul Mac, #550, Invio C, i rami voce, #554, #542). Tutto giustificato;
   - il blocco #544 è spostato per intero in «Riserve aperte»: il titolo ha solo 2 inserti, le righe S-1…S-7 e LEGGIMI sono identiche;
   - «Da fare sul Mac» di main c'è tutto, compresa la riga della gabbia «installare solo dopo il merge della #560»;
   - c'è una sola «Ultimo aggiornamento», con tutte le voci «prima:» di main e di HEAD. L'unica eccezione è «24-12 sera», sostituita da «24-12 sera, tardi» della stessa chat in be5a0bf0, cioè prima di questo merge;
   - nessun identificativo (pullrequestreview, issuecomment, R-…, SHA) perso.
4. Le «decisioni umane» dei log scartati della #544 sono nello stato: il merge è fatto e l'installazione dopo la #560 è in «Da fare sul Mac». Mancano invece alcune riserve del §7 (vedi R-1105CRM-2).

**Elementi del diff esaminati**

- `gas.py:7927` — riga «Gabbia Mac» del doctor, che lancia la sonda vera su macOS. Rischio esaminato: che il pull della #544 sul Mac, prima della #560, faccia dare FAIL al doctor (e quindi a stato_gas). Con il profilo non installato, `profilo_allineato` restituisce None, quindi il doctor dà WARN e non FAIL (`gas.py:7945`, `modules/gabbia/__init__.py:200`). Esito: ok. Il blob è uguale a MERGE_HEAD.
- `modules/gabbia/__init__.py:192` — S-1, SHA-256 del profilo installato contro quello del repo. Rischio esaminato: un modulo alterato dall'unione. Il blob è uguale a f02bf36f e i 64 test della gabbia passano sull'export dell'indice (2 saltati). Esito: ok.
- `.github/workflows/ci.yml:266` — passo «Run gabbia suite». Rischio esaminato: il passo perso o duplicato nel merge. Il blob è quello di main; l'albero di main (9f588620) è identico a quello di b1301af3, con unit-suite e handoff-check success su entrambi. Esito: ok.
- `.claude/perimetro_review.txt:41` — `scripts/gabbia/` entra nel perimetro. Rischio esaminato: un gate indebolito. È solo un'aggiunta, arrivata da main. Esito: ok.
- `reports/stato_progetto.md:184` — riga «Bot su 0b604d82 … V-2 BASSA … chiusa nella #560». Rischio esaminato: la V-2 del bot su b1301af3 applicata a metà. La riga dice ancora «chiusa», mentre la #560 è aperta e `reports/stato_progetto.md:187` dice la stessa cosa aperta. Esito: riserva R-1105CRM-1.
- `reports/stato_progetto.md:343` — azioni per M1 (R-1104CRM-2). Rischio esaminato: la V-1 del bot su 6f086074 chiedeva che le azioni conoscessero la #544. La riga parla ancora solo delle #542 e #555. Esito: riserva R-1105CRM-3.
- `reports/stato_progetto.md:130` — «PR aperte». Rischio esaminato: l'elenco non corrisponde a GitHub. Esito: riserve R-1105CRM-3 e R-1105CRM-4.

**Riserve (tutte BASSE, nessuna blocca il commit di merge; da sistemare nel fine-task)**

- **R-1105CRM-1 BASSA**: in `reports/stato_progetto.md:184` sostituire «chiusa nella #560» con «correzione nella #560, aperta: resta aperta fino al suo merge». È la seconda metà della V-2 del bot su b1301af3: il bot citava sia «Requisiti» sia questa riga.
- **R-1105CRM-2 BASSA**: voci del §7 dell'handoff della #544 (scartato con la regola 3) che non stanno in nessun file dell'indice. Dopo il merge della #558 su main resterebbero solo nella storia git:
  - verifica esterna su 078e3c34 (issuecomment-7963660904): V-1 BASSA (il via al merge lo dà l'operatore nella chat che mergia), V-2 e V-3 BASSE e V-4 COSMETICA, date «chiuse nella #560» ma in realtà aperte fino al suo merge;
  - bot su 994f7575 (pullrequestreview-6466338400): V-1 BASSA (resti di una sonda interrotta), anche questa «chiusa nella #560»;
  - limite dichiarato: `kill -9 -1` da non lanciare mentre gira un lavoro vero (vincolo della fetta 3, ripetuto anche nella raccomandazione del bot su b1301af3);
  - il bot su 7874f794 (pullrequestreview-6512128143) non è citato. Il contenuto c'è: le sue V-1 e V-2 coincidono con le V-2 e V-3 su b1301af3.
  Basta una riga in fondo al blocco #544.
- **R-1105CRM-3 BASSA**: il verdetto del bot sulla testa della #558, 6f086074 (pullrequestreview-6515832634), non è citato in nessun file. Va sistemato così:
  - la riga #558 (`reports/stato_progetto.md:130`) si ferma alla #1104: va aggiunto il secondo merge f02bf36f (#1105-CRM), con la V-1 BASSA (conflitto, chiuso da questo merge) e la V-2 COSMETICA (stato oltre le 100 righe, come la V-3 precedente);
  - la riga per M1 (`reports/stato_progetto.md:343`) va estesa alla #544: il pull porta anche gas.py, col doctor che mostra «Gabbia Mac» in WARN finché la gabbia non viene installata dopo la #560. I riavvii elencati (bot Telegram compreso) bastano già;
  - handoff §2 da rifare con base f02bf36f, e §3 col commit di merge.
- **R-1105CRM-4 BASSA**: «PR aperte» elenca solo #558 e #413, ma via API (26-12, dopo le 16:49 UTC) sono aperte anche #547, #548, #556, #559, #560, #561 e #562. Non è una perdita del merge (mancano anche su main), ma la sezione si legge come elenco completo. Serve una riga «altre PR aperte di altre chat», così il riepilogo finale non sbaglia.

Note COSMETICHE, senza sigla:
- lo stato ha 381 righe (V-2 del bot, già nota);
- l'anomalia «non riesco a scrivere a M1» dell'ultimo_report scartato della #544 (22-12) non è in nessun file; probabilmente è superata;
- la mia #1104 diceva l'intestazione vecchia «contenuta per intero»: il «24-12 sera» c'è solo nella forma aggiornata «24-12 sera, tardi».

**Rischi esplicitamente esclusi (non verificati)**

- Stato reale del Mac (commit, servizi): il classificatore della modalità automatica ha negato la sola lettura di `git log -1` sul Mac. Che il Mac sia «ancora a ea95cc08» resta un'affermazione dello stato, non provata.
- Il comportamento di Seatbelt, sudo e dscl su macOS: qui c'è Linux. Il codice della #544 non l'ho rivisto da capo (review #1071…#1085 e bot su b1301af3). Ho controllato che sia arrivato identico e che non interagisca con i file del ramo, che sono solo documenti.
- Suite del kernel e altre suite non rilanciate: il codice è byte per byte quello di f02bf36f/b1301af3, con unit-suite success. Ho rilanciato solo i test della gabbia.
- La CI sul commit di merge non esiste ancora.

---

Note per chi committa:
- Memoria: ho aggiunto in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md` la riga contatore `#1105-CRM — 2026-12-26 — APPROVATO CON RISERVE — …` e due lezioni datate (la recidiva «cerca con grep la frase citata dal bot in tutto il file» e «PR aperte da confrontare con pulls?state=open»). Le righe sono SOLO nel worktree, NON nell'indice: lo sha256 dello staged è rimasto 6dfd0d1e…, e il marcatore si può generare con `bash scripts/segna_review_ok.sh`. NON ho lanciato `commit_memoria_revisore.sh` perché c'è un merge in corso: la memoria va committata da te dopo il commit di merge.
- Numero: `#1105-G` esiste già su altri rami (mac-gabbia-fetta2b/3/4). Il suffisso -CRM evita la collisione.

### Review di merge #1106-CRM (terzo merge di main, 11b29f8c)

## VERDETTO: APPROVATO CON RISERVE

Review di merge #1106-CRM (PR #558, ramo claude/nifty-galileo-3k7kbm). Merge in corso di origin/main 11b29f8c (#556) sopra HEAD 1c2d3625, base comune f02bf36f. Diff staged rispetto a HEAD: 6 file, +287/−7. sha256 `414828912d904bd1600df877f05253d81d58718eaa8468443d621562d9baa236` (scripts/hash_diff_staged.sh), uguale all'inizio della review, alla fine e dopo aver scritto la riga di memoria.

Prima ho letto CLAUDE.md §5, reports/stato_progetto.md (le sezioni «Su main», «PR aperte», «Riserve aperte», «Da fare sul Mac») e la mia memoria (#1072-S, #1104-CRM, #1105-CRM). Wall of Shame: nessuno slicing della history, nessuna simulazione dell'output dei tool. Il codice che entra è quello di main, già revisionato con #1061-S…#1072-S.

**Verifiche meccaniche**
- `git diff --cached origin/main`: solo i 9 file della PR (CLAUDE.md, bacheca, crm/decisioni, lavoro_parallelo, i 3 log, stato, memoria). Nessun file di codice.
- server.py, conftest, test_unit_voice_server e LEGGIMI sono i blob di MERGE_HEAD. CLAUDE.md, bacheca, decisioni e lavoro_parallelo sono quelli di HEAD (su questi file main = base, quindi non è una modifica nuova). I 3 log sono quelli di HEAD.
- `ls-files -u` vuoto, worktree = indice, `--check` pulito, nessun marcatore di conflitto.
- CI su 11b29f8c, il cui albero del codice è identico all'indice: unit-suite e handoff-check success.
- Memoria: le righe indice−HEAD coincidono esattamente con quelle base→main (#1061-S…#1072-S). L'indice è main più le 5 righe #1104/#1105 in coda: nessuna riga persa.
- Stato: le uniche righe nuove di main sono la #556 e le due intestazioni rinominate di #555/#542 (i loro corpi ci sono). Nessuna riga del ramo è tolta dal merge. Il controllo degli identificativi dà 0 persi: «#1090» stava solo nella riga #554 «aspetta», tolta già in #1104. C'è una sola «Ultimo aggiornamento».
- La riga #556 di main è contenuta per intero in «Riserve aperte». L'esito del bot su 7d12552c (pullrequestreview-6515905557, V-1…V-4) è riportato fedelmente: l'ho confrontato con l'API.
- «PR aperte» corrisponde a `gh api pulls?state=open`: #558, #547, #548, #559, #560, #561, #562, #413.

**Elementi del diff esaminati**
- `modules/voice/server.py:139`: `scrivi_trascrizione`, blob di main. Rischi: errore propagato (§9) e parlato nel log. Tutto il corpo sta in try/except, il warning porta solo il nome del tipo di eccezione, si scrive solo fuori dalla root. Esito: ok.
- `modules/voice/server.py:2139`: chiamata dall'esito ok/vuota in `_do_stt`. Rischio: un cambio di flusso nel merge. Il file è identico a main e il flusso di `_do_stt` non cambia. Esito: ok (il test con X-Gas-Seguito che manca è la V-3 del bot, tracciata).
- `tests/conftest.py:47`: delenv di GAS_VOCE_LOG_TRASCRIZIONE nell'autouse. Rischio: suite che scrivono nel file vero. Sull'export dell'indice, con la variabile esportata e una HOME finta, 19 test delle trascrizioni passano e nessun file viene scritto. Esito: ok.
- `scripts/voce/LEGGIMI.md:214`: dice dove sta il file e come cancellarlo. Esito: ok (la frase «l'audio non si salva mai» detta in assoluto è COSMETICA, tracciata).
- Contesto: `reports/stato_progetto.md:166` (riga #556 in «Riserve aperte») corretta; `reports/stato_progetto.md:117` e `reports/stato_progetto.md:347` stantie (R-1106CRM-2).

**Riserve**
- **R-1106CRM-1 BASSA**: la decisione 2 del §0 della #556, che il merge scarta, non è in nessuna voce di «Da fare sul Mac». È questa: dopo il pull, `GAS_VOCE_LOG_TRASCRIZIONE=1` nel `.env` (scelta dell'operatore), riavvio del server voce, e l'avviso che il parlato resta in `~/.gas_trascrizioni` finché non si lancia `rm -r ~/.gas_trascrizioni`. Lo chiedono anche la raccomandazione del bot su 7d12552c e la V-3 della verifica su 2ca7af42. Oggi è citato solo nella riga delle riserve.
- **R-1106CRM-2 BASSA (sonda sul Mac, in sola lettura)**: `~/Gas` è a **f02bf36f** dal 27-12 alle 00:32:41 UTC (reflog: pull --ff-only). Server voce, ascolto e Telegram sono stati riavviati tra 00:32:41 e 00:32:43 UTC (`ps -o lstart`). Lo stato dice ancora «ea95cc08» in `reports/stato_progetto.md:117` e nella voce per M1 di `reports/stato_progetto.md:347`, che chiede un pull e dei riavvii già fatti. Manca invece il pull della #556 (mergiata 40 secondi dopo) con il riavvio del server voce. La scorciatoia SIGUSR1 non l'ho verificata.
- **R-1106CRM-3 COSMETICA**: dal §7 della #556 scartato non sono nello stato R-1065S-2, le V-4/V-5 della verifica su 2ca7af42 (hard link nella root, frase del LEGGIMI) e «non verificato sul Mac». La riga #558 dice ancora «main unito due volte»: mancano il terzo merge (11b29f8c, #1106-CRM) e il bot su 1c2d3625 (pullrequestreview-6515934119: V-1 COSMETICA, ordine delle fette nell'handoff; V-2 COSMETICA, stato di 383 righe).

**Rischi esclusi**
- Suite completa di test_unit_voice_server non rieseguita: dopo 300 s il timeout l'ha interrotta nel container. Copertura: albero del codice identico a 11b29f8c, che ha unit-suite success, più il sottoinsieme delle trascrizioni rieseguito.
- Comportamento reale delle trascrizioni sul Mac (umask, HOME sotto launchd) non verificato: la #556 non è ancora sul Mac.
- Contenuto di CLAUDE.md, decisioni e lavoro_parallelo non riesaminato: è uguale a HEAD, già revisionato in #1104-CRM e #1105-CRM.

**Memoria**: ho aggiunto le righe #1106-CRM (contatore) e una lezione in coda a /home/user/Gas/.claude/agents/memoria_revisore.md, solo nel worktree, **fuori dall'indice**: `git diff --stat` mostra +2 righe e lo sha256 dello staged non cambia. Non ho lanciato commit_memoria_revisore.sh perché il merge è in corso. Chiudi il merge con `git commit` senza `-a` e senza `git add` della memoria, altrimenti lo staged cambia e il marcatore non torna. Committala dopo con `bash scripts/commit_memoria_revisore.sh`.

Per il riepilogo all'operatore: il Mac è già a f02bf36f con i riavvii fatti (vedi R-1106CRM-2), ma manca ancora il pull della #556 con il riavvio del server voce.

## §5 DELTA TEST DEL MOTORE

- Nessuna modifica del ramo CRM al motore né ai test: rispetto a main `gas.py`, `brains/`, `modules/`, `tests/` sono identici. Il merge porta da main codice e test della voce (#542, #555), già verdi sulla CI della testa 7cb18c00 della #555 (stesso albero di 18645e35), codice e test della gabbia (#544), verdi sulla CI della sua testa b1301af3, e delle trascrizioni (#556), verdi sulla CI della sua testa 7d12552c.

## §6 STATO CI

Run sul branch alla scrittura (`gh api actions/runs?branch=claude/nifty-galileo-3k7kbm`, le ultime 3):

```
51980099139 verifica-bot 1c2d3625 completed success
51980097145 CI 1c2d3625 completed success
51977575453 verifica-bot 6f086074 completed success
```

Check-runs su 1c2d3625 (testa precedente della #558, fine-task dopo il secondo merge di main): `unit-suite` success, `handoff-check` success, `verifica-bot` neutral (PR sulla macchina del bot: decide l'operatore, che ha detto «mergia se verde»; verdetto APPROVATO CON RISERVE, due COSMETICHE). Su 6f086074, bf5f000b, 0404da81 e be5a0bf0: `unit-suite`, `handoff-check` success, `verifica-bot` neutral.

Mappatura dei commit: i fine-task fino a 1c2d3625 testati come sopra (i primi due merge di main e le memorie #1104/#1105 sono dentro 6f086074 e 1c2d3625); il terzo merge (e35dc3b4), la memoria #1106 e il commit di fine-task che contiene questo handoff non hanno ancora una run alla scrittura (partono col push). L'albero del codice di main 11b29f8c è uguale a quello dell'indice del merge, verde su `unit-suite` e `handoff-check`.

## §7 RISERVE APERTE

- #557, bot (pullrequestreview-6499873121) e verifica esterna (https://github.com/Gasss23/Gas/pull/557#issuecomment-8042982123): V-1 BASSA (prima riga dello script fuori dal blocco degli errori «sicuri»; in pratica non capita; direzione sicura), V-2/V-3 COSMETICHE; tracciate in `reports/stato_progetto.md`.
- R-1100CRM-1/2 COSMETICHE, tracciate.
- V-1 BASSA della #550 (CLAUDE.md §3 non allineato alla regola 6): si chiude con il merge di questa PR.
- Bot sulla #558 su be5a0bf0 (neutral, APPROVATO CON RISERVE): V-1 BASSA e V-2 COSMETICA corrette nel giro del 26-12.
- Bot sulla #558 su 0404da81 (neutral, APPROVATO CON RISERVE): V-1 BASSA (copia del `.env` sul Mac, seconda copia in chiaro dei segreti senza data di rimozione: tolta dalla chat CRM dopo aver controllato che il `.env` avesse solo righe in più) e V-2 COSMETICA (frase vecchia rimasta nella riserva della #550: tolta), corrette in questo giro.
- Bot sulla #558 su bf5f000b (neutral, APPROVATO CON RISERVE, pullrequestreview-6515681776): V-1 BASSA (conflitto) e V-2 BASSA (regola 6) corrette; V-3 COSMETICA (stato oltre le 100 righe) resta come nota.
- Review di merge #1104-CRM: R-1104CRM-1..4 BASSE, chiuse nei report del fine-task 6f086074.
- Bot sulla #558 su 6f086074 (neutral, APPROVATO CON RISERVE, pullrequestreview-6515832634): V-1 BASSA (conflitto per la #544) chiusa col secondo merge; V-2 COSMETICA (lunghezza dello stato) resta come nota.
- Review di merge #1105-CRM: R-1105CRM-1..4 BASSE, chiuse nei report del fine-task 1c2d3625.
- Bot sulla #558 su 1c2d3625 (neutral, APPROVATO CON RISERVE, pullrequestreview-6515934119): V-1 COSMETICA corretta; V-2 COSMETICA (lunghezza dello stato) resta come nota.
- Review di merge #1106-CRM: R-1106CRM-1/2 BASSE e -3 COSMETICA, chiuse nei report di questo commit.
- Restano quelle nello stato.

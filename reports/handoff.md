# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-19 — analisi interna dei bug su tutto il repo e correzioni del CRM (chat CRM, PR #533)

---

## §0 DECISIONI UMANE RICHIESTE

1. **Chi corregge i bug delle altre zone** elencati in `reports/analisi_bug_2026-12-19.md`: 1 ALTA e 3 MEDIE del Motore (risposte Telegram oltre 4096 caratteri che si perdono; `.gas_voce/verifica/*.pkl` scrivibile senza firma e caricato con pickle, fetta di sicurezza; /clear annullato da un altro kernel; ID dei modelli letti prima del `.env`), 2 MEDIE della voce, 2 MEDIE della macchina di controllo (`scrivi_rep.sh` che committa tutto l'indice; memoria del revisore da 1,9 MB). La chat CRM non tocca le zone delle altre chat: assegnano M1 o l'operatore.
2. **Dati di un collaboratore nel repo pubblico** (`reports/funnel/piano_editoriale_luca.md` e `.pdf`: nome, cognome e profilo Instagram): da confermare se è voluto.
3. Merge della PR #533 secondo CLAUDE.md §10 (merge autonomo esteso se il bot è verde e le riserve aperte sono solo BASSE o COSMETICHE). Sul Mac dopo il merge: `git pull` e riavvio del CRM.

---

## §1 SCOPE & ESITO FETTE

- **Analisi interna dei bug su tutto il repo** (richiesta dell'operatore del 19-12, «analizza tutto»): `FATTA` — sei revisori in parallelo per zona, in sola lettura; ALTE e MEDIE ricontrollate sul codice; elenco in `reports/analisi_bug_2026-12-19.md`, notizia in `reports/bacheca.md`, voce 7 in «Prossimi passi» dello stato.
- **Correzioni del CRM** (`modules/crm/`): `FATTA` — profitto citato solo per il servizio nominato (MEDIA), `posizione --capitale` tutto o niente, copia giornaliera sull'orologio vero, DB 0600, POST chunked → 411; 8 test nuovi e uno rinforzato.

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |   4 ++
 modules/crm/__main__.py            |  10 +--
 modules/crm/motore.py              |  20 ++++--
 modules/crm/server.py              |  17 ++++-
 modules/crm/store.py               |   8 +++
 reports/analisi_bug_2026-12-19.md  |  53 +++++++++++++++
 reports/bacheca.md                 |   1 +
 reports/diff_sessione.md           |  13 +++-
 reports/handoff.md                 | n/d
 reports/stato_progetto.md          |   4 +-
 reports/ultimo_report.md           |  16 ++--
 tests/test_unit_crm.py             | 132 ++++++++++++++++++++++++++++++++++++-
```

NB: regola «n/d» — il conteggio di `reports/handoff.md` non è misurabile al momento della scrittura; riga di totale tolta. Base: e7a257f8 (main dopo il merge della #532, unito nel ramo in 91735b7b; prima la base era 5b013e6f).

## §3 GIT LOG --ONELINE (sessione)

```
dc8e62f7 stato: verifica esterna della #533 e intestazione dopo il merge della #532
91735b7b Merge remote-tracking branch 'origin/main' into claude/nifty-galileo-3k7kbm
f60ba629 fine-task: handoff della sessione (analisi interna dei bug, correzioni del CRM)
2717cd46 report di fine task: analisi interna dei bug e correzioni del CRM
121aa878 stato: PR #533 tra le aperte, riserve delle review #1068-CRM e #1069-CRM
0b7f29c6 analisi interna dei bug del 19-12: elenco per zona, bacheca e stato
c71f342b CRM: correzioni dell'analisi interna del 19-12 (profitto attribuito al servizio giusto, capitale tutto o niente, copia sull'orologio vero, DB 0600, POST chunked rifiutato)
1efdc4df chore(revisore): memoria review #1069 — APPROVATO CON RISERVE
a83b1ef9 chore(revisore): memoria review #1068 — APPROVATO CON RISERVE
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

Commit motore: c71f342b (diff staged revisionato due volte: review #1068-CRM sul primo diff, review #1069-CRM sul diff finale con le correzioni delle riserve). Verdetti incollati integralmente.

### Review #1068-CRM

## VERDETTO: APPROVATO CON RISERVE

Review #1068-CRM. Ramo claude/nifty-galileo-3k7kbm, diff staged sopra 5b013e6f: 5 file, +149/−13. Lo sha256 del diff staged è 3848eb28 ed è uguale prima e dopo la review; worktree = indice per i file del perimetro. Ho fatto le tre letture obbligatorie: CLAUDE.md §5/§8/§9, reports/stato_progetto.md e la memoria del revisore.

**Elementi del diff esaminati**

- `modules/crm/motore.py:263` — profitto citato accanto al nome = solo quello del servizio `attuale` nel mese di riferimento; se è ≤ 0 il testo diventa neutro.
  - Rischio esaminato: numero falso, oppure testo neutro anche nel caso giusto.
  - Sonda, A attiva a 0 e B chiusa a +1.500: HEAD scrive «con Copy A hai chiuso a +1.500 €» (falso); il diff dà il testo neutro.
  - Su componi: con profitto 0 usa i testi neutri, senza numeri. Inoltre `attuale` è il massimo tra le attive, quindi ≤ 0 vuol dire che tutte le attive sono ≤ 0 e il neutro è giusto. Il caso giusto (Copy Oro +1.500) è bloccato da `tests/test_unit_crm.py:4594`.
  - Esito: ok.
- `modules/crm/motore.py:367` — l'aumento cita solo il profitto della propria posizione: `max(…, 0)`, non più `or profitto_msg`.
  - Con profitto negativo il risultato resta il testo neutro, come prima.
  - Esito: riserva R-1068CRM-2, per il test.
- `modules/crm/motore.py:264` — referral invariato.
  - Il commento dice «va bene anche il profitto di tutto il mese», ma il codice usa prima il profitto del servizio migliore.
  - Esito: riserva, dentro R-1068CRM-1.
- `modules/crm/__main__.py:289` — l'importo si legge prima di aprire, poi `apri_posizione(..., capitale_iniziale_cents=)`.
  - Rischio esaminato: posizione aperta senza soldi; riattivazione di una posizione già esistente.
  - `apri_posizione` (`modules/crm/store.py:921`) deposita anche quando riattiva; data e fonte sono le stesse di prima. Con «0» o un importo malformato, `parse_importo` solleva prima della transazione.
  - Esito: ok.
- `modules/crm/server.py:428` — la copia giornaliera si decide su `time.time()`; se l'orologio torna indietro la copia parte subito.
  - Rischio esaminato: copie doppie e timer misti.
  - Una copia in più non fa perdere giorni: la rotazione tiene una copia per giorno più le ultime. `adesso` resta monotonic per la scheda e per la scansione, in modo coerente. `ultimo_backup` non ha altri utenti (grep).
  - Esito: ok, con la riserva R-1068CRM-3.
- `modules/crm/server.py:580` — con `Transfer-Encoding` presente: 411 senza segnare il corpo come letto, quindi `_corpo_in_sospeso` (`modules/crm/server.py:478`) chiude la connessione.
  - Rischio esaminato: rompere client veri.
  - `app.js` manda `JSON.stringify` e quindi sempre Content-Length. Prima un POST chunked veniva trattato come `{}` (il login falliva e contava come tentativo sbagliato), quindi nessun client reale poteva dipendere da quel comportamento.
  - Esito: ok.
- `modules/crm/store.py:628` — chmod 0600 dopo un init riuscito; un errore va in `log.warning`.
  - Sonda con umask 022: il `-journal` nasce 0600. Una connessione già aperta e una seconda istanza dello stesso utente leggono e scrivono normalmente.
  - Il DB demo, `.gas_memory_crm_demo.db`, è dello stesso utente: nessun effetto. `":memory:"` dà solo un warning, nessun crash (non è usato).
  - Esito: ok.

**Test**

- `tests/test_unit_crm.py`: 251 passed in locale.
- In un worktree a HEAD con i test nuovi, 6 dei 7 test nuovi falliscono, come dichiarato.
- Wall of Shame: niente slicing della history e niente simulazione di tool nel diff (grep). Il §9 è rispettato.

**Riserve (tutte BASSE)**

- **R-1068CRM-1 BASSA, preesistente, non introdotta**: «mai un numero falso» NON è raggiunto del tutto.
  - Nei testi dove il numero non sta accanto al nome (cross_sell livelli 2-3, referral livello 1) va il profitto del servizio migliore, che può superare il risultato del cliente.
  - Sonda: A +2.000, B −800, entrambe attive. Il motivo dice +1.200 €, il messaggio +2.000 €; il livello 3 direbbe «i tuoi numeri parlano chiaro (+2.000 € a maggio)».
  - Con tutte le posizioni in pausa il testo dice «con il tuo servizio hai chiuso a +1.500 €», ma è la somma di due servizi.
  - Il rischio è attenuato perché l'operatore approva ogni messaggio e vede il totale vero. La correzione è avere un numero per segnaposto in `modules/crm/messaggi.py`: fetta a parte.
- **R-1068CRM-2 BASSA, test**: il mutante «aumento sempre neutro» (`modules/crm/motore.py:367` sostituito con `0`) sopravvive a tutti i 251 test.
  - `tests/test_unit_crm.py:409` controlla «10.000 €» e «Copy Oro», che compaiono anche nel testo neutro.
  - Va aggiunto `assert "+1.500 €" in p["messaggio"]`.
- **R-1068CRM-3 BASSA, test**: il ramo «orologio tornato indietro» di `modules/crm/server.py:428` non è provato.
  - Il mutante `ora - ultimo >= BACKUP_OGNI_S` supera i 19 test di guardiano e copia.
  - Serve un test con `ultimo_backup` nel futuro.
- **R-1068CRM-4 BASSA, preesistente**: nella scelta a mano con il mese del cliente in perdita, il commento a `modules/crm/motore.py:239` promette «testo neutro, nessun numero».
  - In realtà `profitto_attuale` cita il profitto positivo del servizio migliore. Sonda: A +500, B −600 → «Complimenti: questo mese con Copy A sei già a +500 €. Visto che ti stai trovando bene…», mentre il motivo dice «⚠ mese in corso in perdita… nessun profitto recente da citare».
  - Il comportamento è identico su HEAD. Correzione possibile: `… if rif_profitto > 0 else 0`.
- **COSMETICA**: `capsys` non usato in `tests/test_unit_crm.py:4604`.

**Cosa non ho verificato**

- Il comportamento reale dietro `tailscale serve` e Safari su HTTP/2: non è riproducibile qui. Il fatto che la dashboard funzioni oggi dal telefono implica che arrivi Content-Length.
- Il chmod su exFAT, iCloud o macOS (solo Linux qui) e il caso futuro di un CRM letto da un utente diverso sulla VPS.
- Il fallimento di T93a in `tests/test_unit_kernel.py`: il diff non tocca il kernel, non l'ho rieseguito.
- `reports/analisi_bug_2026-12-19.md` e i report non in stage: fuori dal perimetro.

**Memoria**

- Riga #1068-CRM e una lezione aggiunte in `/home/user/Gas/.claude/agents/memoria_revisore.md`, committate da sole (a83b1ef9). Il diff staged è intatto: sha 3848eb28.
- Lezione: il test del caso giusto deve cercare il numero del profitto; un solo numero non può andare bene sia per i testi col nome del servizio sia per quelli senza.
- Sonde in `/tmp/claude-0/s/489192101350/scratchpad/sonde/`.

Puoi creare il marcatore con `bash scripts/segna_review_ok.sh` e committare; le riserve R-1068CRM-1…4 vanno tracciate in `reports/stato_progetto.md`.

### Review #1069-CRM

## VERDETTO: APPROVATO CON RISERVE

Review #1069-CRM. Secondo giro sul diff staged di `claude/nifty-galileo-3k7kbm` (base 5b013e6f): 5 file, +174/−13. Lo sha256 del diff staged è 1f62f34c, uguale prima e dopo la review; per i 5 file il worktree coincide con l'indice. Fuori dall'indice restano modificati solo reports/bacheca.md e reports/stato_progetto.md.

Letture fatte prima della review: CLAUDE.md (sez. 5, 8, 9), reports/stato_progetto.md (in modo mirato) e la mia memoria. Nel diff non c'è slicing della history né simulazione di tool, e il diff non tocca `run_turn`, `_get_window` o il cap di 10 iterazioni.

**Elementi del diff esaminati**

1. `modules/crm/motore.py:264` — se `rif_profitto <= 0` allora `profitto_attuale = 0`, quindi testo neutro (R-1068CRM-4). Rischio esaminato: che renda neutro anche un caso giusto. Con soglia > 0, `rif_profitto` è ≤ 0 in un solo caso: la scelta a mano con entrambi i mesi ≤ 0 (ramo di motore.py:238-240). Sonde lanciate:
   - a mano, +300 a maggio solo su Copy Oro: il messaggio dice «a maggio con Copy Oro hai chiuso a +300 €»;
   - a mano, giugno A +500 e B +100: l'aumento dice «Con Copy A questo mese sei già a +500 €».
   - Esito: **ok**, il numero del servizio nominato resta.
2. `modules/crm/motore.py:374` — l'aumento usa `max(p.profitto_per_mese.get(rif_mese, 0), 0) if rif_profitto > 0 else 0`. Rischio: perdita o guardia senza test.
   - Il mutante «aumento sempre 0» viene ucciso da `tests/test_unit_crm.py:422` (`"+1.500 €"`): R-1068CRM-2 chiusa.
   - Il mutante «senza `if rif_profitto > 0`» invece **resta vivo su tutta la suite** (253 passati).
   - Una mia sonda lo uccide: scelta a mano, cliente con solo Copy A e Copy B; marzo A +3.000, maggio A −100, giugno A +500 e B −600. Il mutante cita «+500» sotto Copy A.
   - Esito: **riserva** (R-1069CRM-1).
3. `modules/crm/motore.py:272` — `profitto_msg` del referral. Rischio: un numero nel referral col mese in perdita. Sonda: a mano, A +500, B −600, proposta accettata di recente, quindi parte il referral. Il testo è neutro, senza «€». Esito: **ok**. L'incoerenza tra servizio migliore e totale del cliente resta R-1068CRM-1, già tracciata.
4. `tests/test_unit_crm.py:4667` — test nuovo `test_scelta_a_mano_con_mese_in_perdita_testo_neutro`. Rischio: che passi anche sulla versione del #1068. Il mutante «senza il ramo `rif_profitto <= 0`», cioè la versione del #1068, fa fallire proprio questo test (1 fallito, 252 passati). Esito: **ok**.
5. `tests/test_unit_crm.py:4643` — parametro +3600 s (ultima copia nel futuro). Il mutante `ora - ultimo >= BACKUP_OGNI_S` in `modules/crm/server.py:428` fa fallire il caso `[3600.0]`. R-1068CRM-3 chiusa. Esito: **ok**.
6. Ricontrollo delle parti già viste nel #1068: `modules/crm/store.py:631` (chmod 600 dopo un init riuscito, il `return` nell'except non salta nulla), `modules/crm/server.py:580` (411 sui POST chunked), `modules/crm/__main__.py:289` (capitale nella stessa transazione). Sono invariate e coerenti col #1068. Esito: **ok**.

**Riserve**

- **R-1069CRM-1 BASSA** — nessun test copre la guardia `if rif_profitto > 0 else 0` dell'aumento in `modules/crm/motore.py:374`. Il test nuovo esercita solo il cross_sell. Per un test servono: scelta a mano, nessun servizio nuovo da proporre, ROI positivo nei mesi chiusi e totale del mese ≤ 0 (lo scenario della sonda al punto 2).
- **R-1069CRM-2 BASSA** — c'è un solo altro percorso con `rif_profitto` ≤ 0: la scansione automatica con `GAS_CRM_SOGLIA_EURO=0` (il minimo ammesso è 0, `modules/crm/motore.py:85`) e totale del mese a 0. Esempio: A +500, B −500.
  - Prima HEAD e la versione del #1068 citavano «+500 €» con Copy A; ora il testo è neutro. Non è un caso giusto perso: il cliente ha un netto di 0, e il testo neutro è coerente col punto 3 («mai messaggi legati alle perdite»).
  - Il motivo dice però «scelta dell'operatore, nessun profitto recente da citare» anche nella scansione automatica (`modules/crm/motore.py:279`). Questo è preesistente: il diff non tocca quella riga.

**Test**
- tests/test_unit_crm.py: 253 passati (rilanciati da me).
- 4 mutanti provati: 3 uccisi, 1 vivo (R-1069CRM-1).
- Dopo ogni mutante i file sono stati ripristinati, con `cmp` sul backup e lo sha del diff staged invariato.
- Le sonde stanno nello scratchpad e non sono nel repo: /tmp/claude-0/s/489192101350/scratchpad/r1069/test_sonda_1069b.py e /tmp/claude-0/s/489192101350/scratchpad/r1069/test_sonda_1069c.py.

**Cosa NON ho verificato**
- Il comportamento sul Mac reale (sonno del Mac con la copia giornaliera, permessi del DB già esistente in `~/Gas`): non è riproducibile qui, è provato solo con i test sull'orologio e su tmp_path.
- La resa grafica dei testi neutri su WhatsApp.
- Non ho rilanciato la suite intera del repo, solo quella del CRM: il diff tocca solo modules/crm e il suo test.

**Memoria**
- Riga `#1069-CRM` e una lezione aggiunte in /home/user/Gas/.claude/agents/memoria_revisore.md.
- Committate con `scripts/commit_memoria_revisore.sh` (commit 1efdc4df, solo quel file); l'indice del diff sotto review è intatto.
- Lezione nuova: quando una correzione mette la stessa guardia in due punti, va provato un mutante per ciascun punto.

## §5 DELTA TEST DEL MOTORE

- `tests/test_unit_crm.py`: 244 → 253 test (8 test nuovi, uno dei quali parametrizzato su due casi; un'asserzione in più in `test_dopo_un_no_al_servizio_propone_aumento_di_capitale`; un test esistente con `ultimo_backup` su `time.time()`). 253 passed in locale.
- Nessuna modifica a `gas.py`. In `tests/test_unit_kernel.py` T93a fallisce in questo container anche senza il diff (provato con git stash): ambiente, non questo diff.

## §6 STATO CI

Run del branch `claude/nifty-galileo-3k7kbm` alla scrittura (`gh api …/actions/runs?head_sha=<sha>`):

```
50521278140 verifica-bot f60ba629 in_progress null
50521262227 verifica-bot f60ba629 completed skipped
50521260190 CI f60ba629 in_progress null
50521119999 verifica-bot 0b7f29c6 completed skipped
50521095012 CI 0b7f29c6 in_progress null
```

Mappatura commit→run:
- 0b7f29c6 (primo push della PR #533): CI 50521095012; verifica-bot saltato (etichetta non ancora messa).
- f60ba629 (fine-task precedente): CI 50521260190 in corso (handoff-check success); verifica-bot 50521278140 in corso dopo l'etichetta `verifica`, 50521262227 saltato (partito prima dell'etichetta).
- 91735b7b (merge di main), dc8e62f7 e commit di fine-task (questo handoff): run non ancora disponibili alla scrittura dell'handoff.

## §7 RISERVE APERTE

- R-1068CRM-1 BASSA (preesistente): nei testi dove il numero non sta accanto al nome del servizio (cross_sell livelli 2-3, referral) va il profitto del servizio migliore, che può superare il netto del cliente; correzione con un numero per segnaposto in `modules/crm/messaggi.py`, fetta a parte.
- R-1069CRM-1 BASSA: nessun test sulla guardia `if rif_profitto > 0 else 0` dell'aumento.
- R-1069CRM-2 BASSA (preesistente): con `GAS_CRM_SOGLIA_EURO=0` il motivo della scansione automatica dice «scelta dell'operatore, nessun profitto recente da citare».
- COSMETICA (dall'analisi): l'import CSV numera le righe in due modi negli errori.
- Verifica esterna su f60ba629 (https://github.com/Gasss23/Gas/pull/533#issuecomment-7872121338, APPROVATO CON RISERVE, nessuna ALTA o MEDIA): V-1 BASSA = R-1069CRM-1, V-2 BASSA = R-1068CRM-1, V-3 COSMETICA (il guardiano usa due orologi, monotonic e `time.time()`: nessun bug).
- Chiuse in questa PR: R-1068CRM-2, R-1068CRM-3, R-1068CRM-4 e la COSMETICA (`capsys` non usato), corrette prima del commit e verificate dalla review #1069-CRM.
- Restano quelle registrate nello stato (tra cui la V-2 COSMETICA della #493: stato oltre le 100 righe).

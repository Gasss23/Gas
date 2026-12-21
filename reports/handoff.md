# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-19/20 — proposta: comandi sul Mac in una gabbia, prove nella copia e chiave di arresto (sotto-chat di M1, priorità dell'operatore del 19-12)

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #534 (https://github.com/Gasss23/Gas/pull/534), numero e URL dalla risposta di `gh api repos/Gasss23/Gas/pulls -X POST`. Solo documenti, quindi vale la regola di merge di CLAUDE.md §10; la mergia M1.
2. Le 9 scelte del §8 sono DECISE dall'operatore il 20-12 (chat M1). Restano cinque punti aperti per M1, nel §8 della proposta:
   1. installazioni dentro la copia;
   2. salvavita al 20% per tutto Gas o solo qui;
   3. protezione contro gli errori;
   4. «solo PR» coi permessi di GitHub (fork di un account di Gas o «Restrict updates»);
   5. PR aperte da Gas fuori dal merge autonomo, sempre al «mergia» dell'operatore (regola proposta).

---

## §1 SCOPE & ESITO FETTE

- **Fetta 1 — proposta scritta, senza codice**: `FATTA` (`reports/proposta_comandi_mac.md`). Copre:
  - lo stato di oggi;
  - 6 opzioni di gabbia (A-F, compresa la strada B), con la raccomandazione Seatbelt più un utente macOS separato;
  - i tetti e la chiave di arresto;
  - cosa resta a firma;
  - le prove in una copia del repo;
  - le fette e le decisioni.
- **Stato e roadmap**: `FATTA` (riga della PR #534, decisione 16, voce in R10).
- **Correzioni dal bot su ee509cf5** (failure per due riserve medie del documento e una bassa): `FATTA` in 53d15f5b. Correzioni:
  - V-1: `manutenzione` e strada B citate, decisione 7 come conferma della scelta del 9/11;
  - V-2: fuga dal gruppo di processi dichiarata, frase sulla fork bomb corretta, utente separato requisito della gabbia;
  - V-3: notte collegata alle regole già scritte.
- **Correzioni dal bot su bc6f251b** (success, APPROVATO CON RISERVE, una bassa e una cosmetica): `FATTA`. Correzioni:
  - V-1: copia e venv di prova fuori dalla home e dell'utente separato, regola `sudo` anche per l'uccisione dei processi;
  - V-2: riassunti allineati, compresa la descrizione della PR.
- **Bot su 0c592a8d** (success, APPROVATO CON RISERVE, tre note minori per la fetta 2): registrate nello stato.
- **Merge di main dopo la #533** (a7e656b0, review #1070): `FATTA`; R-1070-1 bassa sistemata nello stato.
- **Correzioni dal bot su 2c332d09** (success, due note basse): `FATTA`. V-1: regola `sudo` con le tre strade per passare la copia, venv di prova preparato fuori dalla gabbia. V-2: diff prodotto dentro la gabbia (poi, con 0d302253, ricevuto come uscita di un comando), collegamento a `~/Gas` tolto.
- **Correzioni dal bot su 8337558e** (failure per V-1, riserva media del disegno): `FATTA`. V-1: «Regole di sicurezza tra Gas e la copia» nel §5 (il kernel non apre né scrive file della copia, id casuale, creazione in un colpo solo), requisito delle fette 3-5. V-2 (bassa): impronta del diff salvata alla firma, test validi solo in CI.
- **Correzioni dal bot su 0d302253** (success, tre note basse e una cosmetica): `FATTA`. Clone preparato prima del passaggio, pulizia della copia fatta dall'utente separato, tetti sui suoi processi, frasi dei report allineate.
- **Merge di main dopo la #535** (caa3c75d): `FATTA`, solo report, revisore non richiesto.
- **Correzioni dal bot su a05a7f23** (failure per V-1, riserva media del disegno): `FATTA`. V-1: `git clone --no-local` e regola 5 (nessun collegamento fisico con `~/Gas`). V-2 (bassa): regola 6 (cartella madre non scrivibile dall'utente separato).
- **20-12, merge di main dopo #536-#540** (b3169e0b): `FATTA`, solo report, revisore non richiesto.
- **20-12, decisioni dell'operatore sul §8** (chat M1, via M1): `FATTA`. Ci sono il §8 «DECISE» con conseguenze e punti aperti, il nuovo ordine delle fette e i dati del Mac verificati da M1; tolta la richiesta all'operatore di lanciare i comandi.
- **Note del bot su f71dceea** (success, due basse e una cosmetica): restano per la fetta 2.
- **Correzioni dal bot su 092ae737** (failure per V-1, riserva media): `FATTA`. V-1: regola proposta «PR di Gas sempre al mergia dell'operatore» e impronta del diff senza firma; V-2: rischio residuo del token di Claude nella gabbia; V-3/V-4: riassunti e numeri delle fette allineati.
- **21-12, merge di main dopo la #541 e note del bot su e0e01a20** (success, solo basse): `FATTA`. V-1 e V-3 come requisiti nel §8 (proxy «solo elenco», PR di notte), V-2 e V-5 riassunti allineati, V-4 riga #534 dello stato accorciata.
- **Fette 2-7** (nuovo ordine del §7: gabbia, strada B, diff ed esito, token e PR, `run_command`, salvavita e `manutenzione`): `DEFERITA — la fetta 2 parte dopo il merge della #534 (M1)`.

---

## §2 GIT DIFF --STAT (sessione)

BASE = 475129d0 (merge-base con main: main dopo la #541, entrata nel ramo col merge 54008fdd; prima a92a932a, f002cb19, 443b7bb2 ed e7a257f8).

```
 .claude/agents/memoria_revisore.md |   1 +
 reports/diff_sessione.md           |  15 ++++++++++-----
 reports/handoff.md                 | n/d
 reports/proposta_comandi_mac.md    | 342 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
 reports/roadmap.md                 |   3 ++-
 reports/stato_progetto.md          |   6 +++++-
 reports/ultimo_report.md           |  72 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++-----------
```

NB: la riga di `reports/handoff.md` porta `n/d` (il suo conteggio non è misurabile mentre si scrive) e la riga di totale è tolta (regola «n/d», decisione dell'operatore del 2026-10-24).

## §3 GIT LOG --ONELINE (sessione)

```
54008fdd Merge di main (dopo la #541) nella #534 e note del bot su e0e01a20
e0e01a20 docs(proposta): PR di Gas fuori dal merge autonomo, token di Claude nella gabbia (bot su 092ae737)
092ae737 docs(fine-task): report della #534 con le decisioni dell'operatore sul §8
b3169e0b Merge di main (dopo #536-#540) nella #534 e decisioni dell'operatore sul §8
f71dceea docs(proposta): clone senza collegamenti fisici e cartella madre protetta (bot su a05a7f23)
a05a7f23 docs(proposta): note del bot su 0d302253 e report della #534 dopo il merge della #535
caa3c75d Merge di main (dopo la #535) nella #534
0d302253 docs(proposta): regole di sicurezza tra Gas e la copia (bot su 8337558e), report della #534
8337558e docs(proposta): regola sudo e diff con l'utente separato (bot su 2c332d09), report della #534
2c332d09 docs(fine-task): report della #534 dopo il merge di main con la #533
a7e656b0 Merge di main (dopo la #533) nella #534
0c592a8d docs(proposta): correzioni del bot su bc6f251b e report della #534
bc6f251b docs(fine-task): report della #534 dopo le correzioni del bot
53d15f5b docs(proposta): correzioni del bot sulla #534 (manutenzione, fuga dei processi, notte)
ee509cf5 docs(fine-task): report della proposta comandi sul Mac in una gabbia, PR #534
24442480 docs(proposta): comandi sul Mac in una gabbia, prove nella copia e chiave di arresto
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

Il ramo non tocca il perimetro di review. L'unico commit che ha portato file del perimetro è il merge di main a7e656b0 (file del CRM della #533, identici a main):

Merge a7e656b0 — merge di main 443b7bb2 (dopo la #533), review #1070 (verdetto integrale). Il merge porta da main file del perimetro (CRM e suoi test), identici a main; il ramo resta fuori dal perimetro.

Nota dell'agente, fuori dal verdetto: le righe dello stato citate sotto sono quelle dell'indice del merge; il commit di fine-task aggiunge una riga in «Da fare sul Mac» (R-1070-1) e allunga la riga #534, quindi alcune righe dopo la 111 scendono di uno.

## VERDETTO: APPROVATO CON RISERVE

Review #1070, merge in stage di origin/main 443b7bb2 (porta la #533 del CRM) dentro `claude/mac-comandi-gabbia` (PR #534, HEAD 0c592a8d, base e7a257f8). Prima ho letto CLAUDE.md, lo stato del progetto e la mia memoria.

**Cosa ho controllato nel merge**
1. **Perimetro**: tutti i 174 file del perimetro nell'indice sono uguali a MERGE_HEAD (stesso contenuto e stessi permessi). Non ci sono file in conflitto e il worktree coincide con l'indice. I file del CRM e i loro test vengono solo da main, il merge non introduce cambi.
2. **File del ramo**: `reports/proposta_comandi_mac.md`, `reports/roadmap.md`, `reports/handoff.md`, `reports/ultimo_report.md` e `reports/diff_sessione.md` sono uguali a HEAD. Memoria e bacheca sono uguali a MERGE_HEAD, perché il ramo non le toccava. L'unico file risolto a mano è `reports/stato_progetto.md`.
3. **Diff della sessione dopo il merge** (indice contro 443b7bb2): solo 6 file in `reports/`, quindi il ramo resta fuori dal perimetro.
4. **Marcatori di conflitto**: nessuno nei file in stage né in quelli del ramo, e `git diff --cached --check` è pulito.
5. **Test**: `tests/test_unit_crm.py` sull'indice unito dà 253 passed, lo stesso numero di #1069-CRM.

**Righe citate**
- `reports/stato_progetto.md:111`: riga «#535 aperta». L'ho confrontata con l'API: #535 è open (head 9dea6f08) e le PR aperte sono esattamente #535, #534 e #413, come nella sezione. Esito: ok.
- `reports/stato_progetto.md:145`: la riga della #533 spostata in «Riserve aperte» con «(mergiata il 19-12, 443b7bb2)». Rischio: perdere riserve nello spostamento. Confronto carattere per carattere con la vecchia riga di MERGE_HEAD (riga 109): cambia solo il titolo, mentre R-1068CRM-1, R-1069CRM-1, R-1069CRM-2, la nota sulla numerazione delle righe CSV e la verifica esterna (V-1, V-2, V-3) restano intatte. L'API conferma #533 merged=true con merge_commit 443b7bb2, che è anche lo SHA di main. Esito: ok.
- `reports/stato_progetto.md:95`: «#533 (443b7bb2) … dopo il pull: riavvio del CRM» in «Su main». Esito: ok.
- `reports/stato_progetto.md:276`: «Pull e riavvii: FATTI … pull a 5942deaf». Rischio: manca l'azione sul Mac per codice appena mergiato. La #533 cambia `modules/crm/` ma in «Da fare sul Mac» non c'è una voce per il suo pull e il riavvio del CRM (è la lezione del 2026-12-11). Il ramo della #535 la aggiunge alla sua riga 275. Esito: riserva (R-1070-1).
- `reports/stato_progetto.md:8`: titolo «Su main (fino a 5942deaf…)», ma la lista ora contiene la #533 a 443b7bb2. Viene da main e la #535 lo porta a 443b7bb2. Esito: riserva cosmetica (R-1070-2).
- `reports/proposta_comandi_mac.md:83`, insieme a `reports/proposta_comandi_mac.md:207`: rete chiusa nella gabbia, con l'opzione 127.0.0.1 che aprirebbe una porta verso server voce e CRM. Rischio: la #533 (DB del CRM a 0600, 411 sui POST spezzati a pezzi) rende vecchia qualche frase della proposta. Nessuna contraddizione, e il DB a 0600 aiuta l'opzione «utente macOS separato» (§8 punto 1). Esito: ok.

**Riserve (da tracciare nello stato)**
- **R-1070-1 BASSA**: in «Da fare sul Mac» manca la voce per la #533, cioè `git pull` in `~/Gas` più `launchctl kickstart -k gui/$(id -u)/com.gas.crm`. Due strade: la aggiungi qui, oppure scrivi che la porta la #535. In ogni caso il riepilogo finale per l'operatore deve dire di fare il pull e riavviare il CRM.
- **R-1070-2 COSMETICA**: titolo «Su main (fino a 5942deaf)» fermo; il prossimo passo 7 (`reports/stato_progetto.md:312`) dice «CRM corretto nella PR #533» senza «(mergiata)»; l'intestazione alla riga 4 ha l'ordine «prima … poi chat CRM … prima» poco chiaro. Tutto ereditato da main.

**Cosa non ho verificato**
- Non ho rifatto la review del codice del CRM: è coperta da #1068-CRM e #1069-CRM sulla #533 e qui è identico a MERGE_HEAD.
- Non ho controllato nel merito tecnico la proposta (comportamento reale di Seatbelt su macOS): non si può riprodurre in questo ambiente e il ramo non è cambiato.
- Non ho girato la suite completa, solo i test del CRM, l'unica parte del perimetro che il merge cambia.
- `handoff.md`, `ultimo_report.md` e `diff_sessione.md` del ramo sono vecchi: li riscrivi tu nel fine-task.

**Memoria**: ho scritto la riga `#1070 — 2026-12-19 — APPROVATO CON RISERVE — …` con Edit in fondo a `/home/user/Gas/.claude/agents/memoria_revisore.md`, senza lezioni nuove (ho applicato quella del 2026-12-11). La modifica è solo nel worktree: non l'ho messa in stage, non ho committato e non ho lanciato `commit_memoria_revisore.sh`. Quando la metti in stage cambia lo SHA del diff in stage: lancia `bash scripts/segna_review_ok.sh` solo dopo.


## §5 DELTA TEST DEL MOTORE

Nessuna modifica a gas.py/tests/.

## §6 STATO CI

Run sul branch al momento della scrittura (`gh api repos/Gasss23/Gas/actions/runs?branch=claude/mac-comandi-gabbia`):

```
50663212524 verifica-bot e0e01a20 completed success
50663209929 CI e0e01a20 completed success
50662797519 verifica-bot 092ae737 completed success
```

NB: «verifica-bot … success» in questo elenco è l'esito della run del workflow; il check `verifica-bot` che conta per il merge lo pubblica la App del bot e può essere diverso (su 092ae737, a05a7f23, 8337558e ed ee509cf5 la run era success e il check failure).

- e0e01a20: CI success (unit-suite, handoff-check), check `verifica-bot` success (APPROVATO CON RISERVE, solo basse e una cosmetica, sistemate in questo giro).
- 092ae737: check failure per V-1 (riserva media), corretta in e0e01a20. b3169e0b: nessuna run (albero di 092ae737).
- Teste precedenti: vedi la storia degli handoff della PR.
- 54008fdd (merge di main dopo la #541) e il commit di fine-task di questo giro: run non ancora disponibile alla scrittura dell'handoff.

## §7 RISERVE APERTE

- Nessuna riserva di revisione (nessun diff motore).
- Bot su e0e01a20 (success): V-1..V-4 basse e V-5 cosmetica; V-1 e V-3 sono requisiti nel §8, le altre corrette in questo commit.
- Bot su 092ae737 (failure): V-1 (riserva media: PR di Gas e merge autonomo), V-2 (bassa: token di Claude nella gabbia), V-3 (bassa: riassunti), V-4 (cosmetica: numeri delle fette), corrette in questo commit.
- Bot su f71dceea (success): due basse e una cosmetica, per la fetta 2.
- Bot su a05a7f23 (failure): V-1 (riserva media del disegno: hardlink del clone locale) e V-2 (bassa: cartella madre), corrette in questo commit.
- Bot su 0d302253 (success): V-1, V-2 e V-3 basse, V-4 cosmetica, corrette in questo commit.
- Bot su 8337558e (failure): V-1 (riserva media del disegno: collegamenti simbolici fra la copia e il kernel) e V-2 (bassa: impronta del diff alla firma), corrette in questo commit.
- Bot su 2c332d09 (success): V-1 bassa («Nient'altro» nella regola `sudo`) e V-2 bassa (git su un repo di un altro proprietario): corrette in questo commit; la scelta della strada per la copia resta alla fetta 2.
- Bot su 0c592a8d (success): V-1 bassa (passaggio della copia all'utente separato senza un terzo permesso `sudo`), V-2 bassa (chi prepara il venv di prova e quando), V-3 cosmetica (§6 dell'handoff: chiarita qui). V-1 e V-2 vanno chiuse nel disegno della fetta 2; nello stato.
- R-1070-1 bassa (passo sul Mac per la #533): aggiunto nello stato. R-1070-2 cosmetica: ereditata da main.
- Bot su bc6f251b (success): V-1 bassa e V-2 cosmetica, corrette in 0c592a8d.
- Bot su ee509cf5 (failure): V-1 e V-2 (riserve medie del documento), V-3 (bassa), tutte corrette in 53d15f5b; nota preesistente sulla lunghezza dello stato (riserva della #493, già registrata).
- Limiti dichiarati nella proposta:
  - Seatbelt è deprecato da Apple e va provato sul Mac vero;
  - senza utente separato un processo può uscire dal gruppo e una fork bomb non si ferma in tempo: per questo l'utente separato è requisito della gabbia (fetta 2);
  - la rete: decisa il 20-12 come rete filtrata (decisione 3 del §8); le porte locali di server voce e CRM restano chiuse.

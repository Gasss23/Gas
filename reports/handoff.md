# HANDOFF — Dossier di fine sessione

**Sessione:** 6 dicembre 2026, deal per broker e obiettivi da rivedere (ramo `claude/nifty-galileo-3k7kbm`, ripartito da main `24acdd1a` dopo il merge della PR #441; l'8-12 unito main `c81f30f2`, merge della PR #435)

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #443 (https://github.com/Gasss23/Gas/pull/443): l'operatore ha detto «mergia» l'8-12. Si mergia quando la CI è verde sulla nuova testa e il bot non ha finding ALTA/MEDIA.
2. Domanda 2 di `reports/crm/domande.md`: gli obiettivi da decidere insieme prima dei primi messaggi veri ai clienti (quanto guadagnare, ogni quanto scrivere).

## §1 SCOPE & ESITO FETTE

- **Fetta 1 — Deal per broker**: REGISTRATA, da costruire. Decisione 24 e fetta 2 di `reports/crm/guida.md` §7 (le fette dopo sono rinumerate). Le cifre solo nel CRM, mai nel repo.
- **Fetta 2 — Obiettivi da rivedere**: REGISTRATA come domanda 2 di `reports/crm/domande.md`. La domanda 1 ora dice che i servizi si inseriscono nel CRM.
- **Fetta 3 — Roadmap**: la riga del CRM in `reports/roadmap.md` cita la fetta «deal per broker» e la domanda 2 (V-1 BASSA del bot sulla #443, verdetto su be742f99).
- **Fetta 4 — Decisione 25**: servizi e commissioni inseriti direttamente nel CRM; domanda 1 ridotta alla parte aperta; copia cifrata descritta allo stesso modo in tutti i report (V-1 BASSA e V-2 COSMETICA del bot sulla #443, verdetto su 44742f55).
- **Fetta 5 — Note e domanda 1**: le note aperte della #441 tornano in `reports/stato_progetto.md`; la domanda 1 è ridotta alla parte aperta (V-1 BASSA e V-2 COSMETICA del bot sulla #443, verdetto su d8111610).
- **Fetta 6 — Merge di main c81f30f2 (#435)**: FATTA, 56ba27a9. Conflitti solo nei report (regola 3 di `reports/lavoro_parallelo.md`). Review #924-CRM APPROVATO CON RISERVE; R-924CRM-1 chiusa in 9d8d5f03 (stato e bacheca).
- **Fetta 7 — Stato**: riga delle richieste nuove; PR #441 mergiata (24acdd1a); V-1 del bot sulla #441 chiusa.

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |   2 +
 reports/bacheca.md                 |   1 +
 reports/crm/decisioni.md           |   5 ++
 reports/crm/domande.md             |   3 +-
 reports/crm/guida.md               |   9 ++--
 reports/diff_sessione.md           |  31 +++++-------
 reports/handoff.md                 | n/d
 reports/roadmap.md                 |   2 +-
 reports/stato_progetto.md          |   5 +-
 reports/ultimo_report.md           |  66 ++++++------------------
```

NB: la riga di `reports/handoff.md` dice `n/d` e manca la riga di totale (regola «n/d»): il conteggio dell'handoff non si può misurare mentre lo si scrive.

## §3 GIT LOG --ONELINE (sessione)

```
9d8d5f03 docs(stato): PR #435 mergiata con la V-1 aperta del bot; notizia in bacheca
3f755358 chore(revisore): memoria review #924 — APPROVATO CON RISERVE
56ba27a9 merge: main c81f30f2 (#435) nel ramo della #443
7d6acb40 docs(fine-task): report aggiornati con le note della #441
bf9d4457 docs(crm): note aperte della #441 nello stato e domanda 1 ridotta alla parte aperta
d8111610 docs(fine-task): report aggiornati con la decisione 25
6036c6f4 docs(crm): decisione 25, servizi inseriti direttamente nel CRM
44742f55 docs(fine-task): report aggiornati con la roadmap
98522e80 docs(roadmap): deal per broker e domanda sugli obiettivi nella riga del CRM
be742f99 docs(fine-task): handoff rigenerato con tutti i commit della sessione
c8ed02c5 docs(fine-task): handoff §6 con la run vera del primo commit
5f7313cd docs(fine-task): report di deal per broker e obiettivi da rivedere
8b2f4fa0 docs(crm): deal per broker e obiettivi da rivedere prima di scrivere ai clienti
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

Il diff della sessione rispetto a main c81f30f2 tocca solo `reports/` e la memoria del revisore. Il merge di main (56ba27a9) portava nell'indice file del perimetro identici a main, quindi è passato dal revisore. Verdetto integrale:

### Review #924-CRM

## VERDETTO: APPROVATO CON RISERVE

Review #924-CRM (serie della chat CRM). Prima ho letto CLAUDE.md, reports/stato_progetto.md (solo le parti che servivano), .claude/agents/memoria_revisore.md e reports/lavoro_parallelo.md (regola 3).

**Diff verificato.** Lo sha-256 del diff staged è e5af9853…af81c, uguale a quello dichiarato. Era lo stesso anche dopo la mia scrittura della memoria, che è rimasta fuori dall'indice. HEAD è 7d6acb40, MERGE_HEAD è c81f30f2 (= origin/main), la base è 24acdd1a. Nessun file resta con conflitti da risolvere e il working tree coincide con l'indice (salvo la memoria, vedi sotto).

**Elementi del diff esaminati**
- `modules/sviluppo/esiti.py:60` — la regex `_COMANDO_OPERATORE` (codice della #435 che arriva da main). Rischi: il file è diverso da main, oppure porta un difetto noto. Esito: **riserva**. Il blob è identico a origin/main, ma la sonda conferma la V-1 BASSA del bot sull'head della #435: `comando_operatore("no 3 volte")` dà `('NO', 3)`, e lo stesso «no 5 minuti». Su Telegram questo scrive un NO non voluto oppure risponde col diniego. Il codice non è di questa PR; il problema è che la riserva non è registrata da nessuna parte (R-924CRM-1).
- `modules/sviluppo/cassetta.py:669` — `{**riscritti, **mem_r}` (correzione R-934MV-1). Rischio: che il merge riporti indietro una correzione di sicurezza della #435. Esito: **ok**, il blob è uguale a main.
- `tests/test_unit_cassetta.py:1544` — il test che tiene la chiave privata fuori dalla portata del modello. Rischio: test perso o vecchio. Esito: **ok**, il blob è uguale a main.
- `reports/stato_progetto.md:10` — la riga della #441 unita a mano. Rischio: righe perse da uno dei due lati. Esito: **ok con nota cosmetica**. Contiene il testo di main (verdetto del bot sulla #441), la frase del ramo sulla copia cifrata («non ancora confermata ATTIVA», più prudente di «SPENTA») e le note aperte del ramo (#922-CRM e #923-CRM). Cosmetico: «La V-1 è chiusa dalla PR #443» è vero solo a metà, perché per la riga della #437 si è tenuto il testo di main, che chiude la V-1 allo stesso modo. Inoltre il «12 scritto a mano» compare due volte nella stessa riga.
- `reports/stato_progetto.md:36` — la riga della firma della #435, venuta da main. Rischio: perdere le decisioni umane e le riserve dell'handoff di main, che il merge scarta (regola 3, `reports/lavoro_parallelo.md:23`). Esito: **ok per quell'handoff**. Ci sono «Restrict updates», `firma-chiavi` con R-911MV-3, R-915MV-1/2, R-920MV-1, R-923MV-1/2, R-927MV-1, H2/H5 e le riserve della verifica esterna #438. R-908MV-1 sta alla riga 31. La «decisione 2» (merge della #435) è superata, perché la PR è mergiata.

**Punto 1 (perimetro uguale a main): confermato per blob.**
- I 17 file toccati solo da main (gas.py, modules/gate, modules/sviluppo, modules/telegram, i 4 test, .claude/esecutore_richieste.md, memoria, bacheca, mani_voce_piano) sono identici a origin/main.
- I 4 file toccati solo dal ramo (reports/crm/decisioni, domande, guida, reports/roadmap) sono identici a HEAD.
- `git diff --cached origin/main` sui percorsi del perimetro dà 0 file.
- La CI di main su c81f30f2 è verde: unit-suite e handoff-check success.

**Punto 2 (stato_progetto.md): nessuna riga persa.** Ho fatto un confronto a multiinsieme base + ramo + main contro l'indice. Le uniche differenze sono le 3 righe modificate da entrambi i lati, unite come descritto sopra, più «Due richieste nuove per il CRM» con «PR #443». Le 3 righe aggiunte da main (verdetti finali #421 e #436, firma Ed25519) ci sono tutte, nello stesso ordine. La riga dell'icona prende «#436 MERGIATA» da main.

**Riserve**
- **R-924CRM-1 BASSA.** Nessuno stato (indice, main, ramo) dice che la #435 è MERGIATA (6-12, c81f30f2, head b1d9e7cb). Manca anche il verdetto finale del bot su quell'head, pubblicato come review e non come commento (lo si legge con `gh api repos/Gasss23/Gas/pulls/435/reviews`): APPROVATO CON RISERVE, neutral, V-1 BASSA sulla regex di `modules/sviluppo/esiti.py:60`. Il precedente è R-922MV-1: chi fa il merge di main riporta nello stato i verdetti finali della PR appena mergiata. Correzione:
  - aggiungere alla riga `reports/stato_progetto.md:36` «PR #435 MERGIATA il 6-12, c81f30f2» e il verdetto finale con la V-1;
  - scrivere una riga in bacheca per la chat Voce/Mani, perché il codice è suo.

  Non blocca: è solo documentazione e il codice è già su main.
- **COSMETICHE.** «La V-1 è chiusa dalla PR #443» alla riga 10. Il «12 a mano» ripetuto. Il 🆕 e «ramo `claude/mani-voce-firma`» sulla riga 36 di una PR ormai mergiata.

**Rischi esclusi esplicitamente**
- Non ho rilanciato i test. I blob del perimetro sono identici a main e la CI di c81f30f2 è success.
- Non è verificabile qui se «l'operatore la sta accendendo» (la copia cifrata su iCloud) sia vero: è un fatto sul Mac.
- Non ho controllato il contenuto di handoff.md, ultimo_report.md e diff_sessione.md del ramo: sono stati tenuti per regola 3 e vanno riscritti a fine-task.
- Dopo il merge la base del gate B diventa c81f30f2, quindi il diff di sessione sarà solo reports/. Le citazioni di codice qui sopra varranno come contesto a HEAD.

**Memoria del revisore**
- La riga `#924-CRM — 2026-12-08 — APPROVATO CON RISERVE — …` e una lezione sono in coda a /home/user/Gas/.claude/agents/memoria_revisore.md. Le ho scritte **solo nel working tree** (stato `MM`), quindi l'hash del diff staged resta e5af9853.
- `bash scripts/commit_memoria_revisore.sh` è uscito con 0, ma non ha salvato niente. In gas_debug.log: «cannot do a partial commit during a merge», con HEAD e indice intatti. Dopo il commit del merge va salvata la memoria da sola: `bash scripts/commit_memoria_revisore.sh`, oppure va inclusa nel commit dei report. La memoria è fuori dal perimetro di review.
- Lezione per il processo: il gate di review blocca anche comandi di sola lettura che contengono «git» e la parola del commit (es. `git log` + jq `merge_commit_sha`). Due miei comandi sono stati bloccati per questo; nessun salvataggio era stato tentato.

## §5 DELTA TEST DEL MOTORE

Nessuna modifica a gas.py/tests/.

## §6 STATO CI

```
completed	success	CRM: deal per broker e obiettivi da rivedere (richieste del 6 dicembre)	verifica-bot	claude/nifty-galileo-3k7kbm	pull_request_target	47713582603	2m16s	2026-12-06T23:01:07Z
completed	success	docs(fine-task): report aggiornati con le note della #441	CI	claude/nifty-galileo-3k7kbm	push	47713580121	12m46s	2026-12-06T23:01:05Z
completed	success	CRM: deal per broker e obiettivi da rivedere (richieste del 6 dicembre)	verifica-bot	claude/nifty-galileo-3k7kbm	pull_request_target	47713295387	2m20s	2026-12-06T22:58:16Z
```

- `8b2f4fa0` (documenti del CRM e stato): run CI 47712707705 (push).
- `5f7313cd` (primo commit dei report): run CI 47712750744 (push).
- `c8ed02c5` (§6 corretto): run CI 47712770887 (push).
- `be742f99` (handoff rigenerato): run CI 47712806480 (push); bot APPROVATO CON RISERVE (V-1 BASSA, roadmap), chiusa in questo giro.
- `98522e80` (roadmap) e `44742f55` (report): run CI 47713067563 sulla testa; bot APPROVATO CON RISERVE (V-1 BASSA, V-2 COSMETICA), chiuse in questo giro.
- `6036c6f4` (decisione 25) e `d8111610` (report): run CI sulla testa; bot APPROVATO CON RISERVE (V-1 BASSA, V-2 COSMETICA), chiuse in questo giro.
- `7d6acb40` (report): run CI 47713580121 success; bot 47713582603 success (APPROVATO CON RISERVE, una COSMETICA: PR #443 da citare nello stato, chiusa al merge di main).
- `56ba27a9` (merge di main), `3f755358` (memoria), `9d8d5f03` (stato e bacheca) e il commit di fine-task che contiene questa versione: run non ancora disponibile alla scrittura dell'handoff. Lo stato vero è sulla pagina della PR #443.

## §7 RISERVE APERTE

- Copia cifrata del CRM non ancora confermata ATTIVA sul Mac: l'operatore la sta accendendo.
- Note aperte della PR #441, in `reports/stato_progetto.md`: il «12» scritto a mano in `scripts/crm/installa.sh` (nessun test lo lega a `TOKEN_MIN`) e l'hook «compact» non provato dopo una compattazione vera.
- Restano le riserve delle PR precedenti in `reports/stato_progetto.md`.

# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-26/28 — «resa dei testi» del CRM (decisione 44), #558 mergiata, main unito, prova dell'invio sul Mac (chat CRM)

---

## §0 DECISIONI UMANE RICHIESTE

1. **Merge di questa PR**: «mergia se verde» dell'operatore del 28-12 (lo fa la chat CRM coi controlli verdi).
2. **Permesso Accessibilità** sul Mac all'app «Claude» e uno sguardo a WhatsApp sul Mac (testo di prova una volta sola): la prova a invio spento è fatta.
3. **Dati per il CRM** (il CRM del Mac è vuoto): servizi e clienti col consenso, quando l'operatore li ha pronti.
4. **Confronto alla pari dei testi**: sì (decisione 45); da scegliere quali testi (proposta: testo 3 contro testo 1, metà e metà, al primo messaggio).
5. **`--attendi`** e **idea 2** (lista preparata da sola con avviso su Telegram): spiegate di nuovo il 28-12, sì o no dell'operatore; **cifre CPA** quando le ha.

---

## §1 SCOPE & ESITO FETTE

- **Fetta 1 — Resa dei testi** (decisione 44): `modules/crm/resa.py`, comando `testi-resa`, 9 test, guida: `FATTA`.
- **Fetta 2 — #558 mergiata** (8d0f7764, «mergia se verde» dell'operatore, dopo tre merge di main nel ramo con review #1104-#1106-CRM): `FATTA`.
- **Fetta 3 — Note del bot sulla #558 su cbe3b873**: V-1 BASSA (prossimo passo 8 «non ancora data») e V-2 COSMETICA (date) corrette nello stato: `FATTA`.
- **Fetta 5 — Secondo giro su 66fce0ae** (bot APPROVATA con riserve, verifica esterna APPROVATO CON RISERVE, nessuna ALTA o MEDIA): V-1 BASSA («sono partiti» in guida e decisione 44) corretta; COSMETICHE tracciate: `FATTA`.
- **Fetta 6 — Main (db9f6b12, con #560 e #559) unito nel ramo** (28-12): conflitti solo nei report (regola 3), codice di main invariato, review di merge #1109-CRM; le sue riserve (solo stato) corrette nel fine-task: `FATTA`.
- **Fetta 7 — Prova dell'invio sul Mac** (28-12, «vai manda prova»): `invio-prova` a invio spento, WhatsApp aperto col testo, Invio non premuto, nessun messaggio partito; permesso Accessibilità mancante: `FATTA`.
- **Fetta 4 — Bot e verifica esterna sulla #563 su 023abe3d**: V-1 MEDIA (testi a gruppi diversi), V-2 BASSE (soglia; messaggi segnati inviati), V-3…V-5 COSMETICHE: corrette, review #1107-CRM e #1108-CRM: `FATTA`.

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |  13 ++++++++++
 modules/crm/__main__.py            |   9 +++++++
 modules/crm/resa.py                | 147 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
 reports/bacheca.md                 |   2 ++
 reports/crm/decisioni.md           |   4 ++--
 reports/crm/guida.md               |   1 +
 reports/diff_sessione.md           |  27 ++++++++++-----------
 reports/handoff.md                 | n/d
 reports/stato_progetto.md          |  73 +++++++++++++++++++++++++++++++--------------------------
 reports/ultimo_report.md           |  85 ++++++++++++++++++++++++++----------------------------------------
 tests/test_unit_crm.py             | 118 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
```

NB: regola «n/d» — il conteggio di `reports/handoff.md` non è misurabile al momento della scrittura; riga di totale tolta. Base: db9f6b12 (main dopo il merge della #559; la #563 era partita da 8d0f7764, main unito il 28-12 col commit di merge del §3).

## §3 GIT LOG --ONELINE (sessione)

```
a0bd98ce chore(revisore): memoria review #1109 — APPROVATO CON RISERVE
888e8f51 Merge di origin/main (db9f6b12: #560 gabbia del Mac fetta 2b, #559 regola del secondo passaggio) nel ramo della #563
f7b91162 chore(revisore): memoria review #1108 — APPROVATO CON RISERVE
6f215b95 fix(crm): resa dei testi — i testi vanno a gruppi diversi, «N sì su M», messaggi «segnati» come inviati
ae7b8a7d chore(revisore): memoria review #1107 — APPROVATO CON RISERVE
f8df0142 chore(revisore): memorie delle review #1101-#1103-CRM (resa dei testi), riportate dal ramo locale in ordine di numero
9dd450f8 docs(crm): decisione 44, resa dei testi costruita
daafca88 feat(crm): resa dei testi — quale testo fa dire «sì» più spesso (decisione 44)
```

NB: i commit di fine-task non compaiono: 023abe3d, 66fce0ae e 5809714f (prime tre teste della #563) e quello che contiene questo file, per costruzione. La resa è stata scritta e revisionata il 26-12 su un ramo locale (base bf5f000b, testa della #558 di allora) e portata qui dopo il merge della #558: il commit del codice ha lo stesso diff staged revisionato in #1103-CRM (sha256 2bcfaa7f…, identico byte per byte perché main non ha toccato quei file); le righe di memoria delle tre review sono riportate in un commit a parte, in ordine di numero. Il titolo di daafca88 («quale testo fa dire sì più spesso») è superato da 6f215b95: i testi vanno a gruppi diversi, la resa non dice quale testo è migliore (V-1 MEDIA di bot e verifica esterna).

## §4 VERDETTO DEL REVISORE (per commit motore)

### Review #1101-CRM (primo giro)

## VERDETTO: APPROVATO CON RISERVE

Review #1101-CRM. Diff staged in /home/user/Gas: 4 file, +170/−0, base bf5f000b (testa della PR #558). sha256 del diff staged (`scripts/hash_diff_staged.sh`): `423e449de5c2acc1889b164aacc96e0a66c91bff3afb5d670a7ca9bc21d775f7`. L'ho rimisurato dopo il commit della memoria ed è identico. Letture fatte: CLAUDE.md sez. 5, reports/stato_progetto.md (Grep mirato sul CRM), memoria_revisore.md (coda e lezioni recenti), reports/crm/decisioni.md 37-44.

**Elementi del diff esaminati**

1. `modules/crm/resa.py:74`: conta una proposta solo se ha `inviata_il`. Rischio esaminato: contare proposte mai partite o ripristinate dall'invio automatico. Ho controllato che `modules/crm/store.py:1385` azzeri `inviata_il` al ripristino. Sonda: inviata → ripristino → non contata; anche la scartata non è contata (il mutante che toglie questo filtro muore). Esito: **ok**.
2. `modules/crm/resa.py:79-87`: smista le proposte per stato. Cosa ho provato:
   - inviata → senza_risposta → accettata: risulta un «sì», giusto, perché conta lo stato attuale.
   - STOP su una proposta inviata (`modules/crm/server.py:987`): diventa rifiutata, quindi conta come «no». Ragionevole.
   - inviata → superata: la tabella `modules/crm/store.py:80` la ammette. Esce «2 inviati, 1 sì, 0 no, 0 senza risposta, 0 in attesa», cioè la somma non torna. Oggi nessun percorso la produce: `modules/crm/motore.py:445` e `modules/crm/motore.py:459` partono solo da da_approvare.

   Esito: **riserva COSMETICA** (R-1101CRM-4).
3. `modules/crm/resa.py:65`: arrotondamento intero a metà verso l'alto, come `_div` in `modules/crm/analisi.py:20`. Sonde: 2/12 → 17, 5/40 → 13, 1/16 → 6, 7/10 → 70. Con 199/200 esce «100% di sì» anche se c'è un no (cosmetico). Esito: calcolo ok. Però il test `tests/test_unit_crm.py:6113` («18,18 → 18») non distingue l'arrotondamento dal pavimento: il mutante «per difetto» sopravvive. **Riserva BASSA** (R-1101CRM-1).
4. `modules/crm/resa.py:76`: un modello NULL diventa «scritto a mano». Rischio esaminato: l'etichetta è sbagliata. Il modello si azzera anche nella riscrittura automatica con Opus (`modules/crm/scrittore.py:322` → `modules/crm/store.py:1416`) e quando il testo cambia al momento dell'invio dalla scheda (`modules/crm/store.py:1341`, verificato con una sonda). La docstring `modules/crm/resa.py:70` parla solo di «riscritto a mano». Esito: **riserva BASSA** (R-1101CRM-2).
5. `modules/crm/resa.py:15-19` (NOMI_TESTI): ho confrontato i nomi con `reports/crm/proposta_whatsapp_upsell.md:59`: livello 1 = testo 3 (principale), livello 2 = testo 1, livello 3 = testo 2. Ho controllato anche `VERSIONE_TESTI_APPROVATI = "d39"` in `modules/crm/messaggi.py:93`. Esito: **ok**. Due note cosmetiche:
   - «d39» è scritto a mano invece di essere preso dalla costante: con una versione nuova i testi d39 resterebbero «principale».
   - Versioni diverse dello stesso livello escono con lo stesso nome («cross_sell:2:v1» e «:v2» danno entrambe «servizio nuovo, livello 2»).
6. `modules/crm/resa.py:60-65` (percentuale di sì): il denominatore include i silenzi (accettate + rifiutate + senza_risposta). La dashboard invece calcola su accettate + rifiutate (`modules/crm/analisi.py:349`) e scrive «Tasso di sì: X% delle risposte» (`modules/crm/web/app.js:394`). Sono due numeri diversi chiamati quasi allo stesso modo. Né l'uscita del comando né `reports/crm/guida.md:63` dicono che i silenzi sono nel denominatore. Esito: **riserva BASSA** (R-1101CRM-3).
7. `modules/crm/__main__.py:621` (`cmd_testi_resa`): sola lettura. `_store` esce con un errore se il DB non si apre (`modules/crm/__main__.py:94`); `proposte()` passa da `_leggi`, che non solleva mai eccezioni (`modules/crm/store.py:696`). Non ci sono scritture né log. Esito: **ok** per §9. Nota cosmetica: se la lettura fallisce a DB aperto, il comando dice «Nessun messaggio inviato finora», che è fuorviante (vale lo stesso per gli altri comandi di lettura).
8. Dati personali: il modello passa dalla regex `modules/crm/store.py:100` (solo `[a-z_0-9:]`), quindi un nome sconosciuto non può contenere dati; il NULL ha un'etichetta fissa. `tests/test_unit_crm.py:6097` controlla che «+39» e «Cliente» non compaiano, con nomi e telefoni veri da `tests/test_unit_crm.py:4729`, quindi il controllo non è a vuoto. Esito: **ok**.
9. Test: ho rilanciato la suite CRM: 326 passati (5 nuovi). 10 mutanti su `modules/crm/resa.py`: 6 uccisi, 4 vivi:
   - M1: arrotondamento per difetto;
   - M2: `senza_risposta` non contata in `resa_testi`; nessun test passa dallo store con senza_risposta, né con senza_risposta → accettata;
   - M4: ordine delle righe invertito;
   - M5: nome del testo 2 sbagliato.

   I mutanti uccisi: filtro su `inviata_il`, accettate, rifiutate, minimo 11, «neutro», silenzi tolti dalle chiuse.

Wall of Shame: non applicabile (nessuna history, nessun modello, nessun tool); guardrail della sez. 8 non toccati. Coerenza: va nella direzione della decisione 44 e della 39 (scegliere il testo coi numeri), sola lettura e zero token.

**Riserve (tutte BASSA o COSMETICA: compatibili col merge autonomo esteso)**
- R-1101CRM-1 BASSA: test mancanti per M1 e M2. Servono un test via store con inviata → senza_risposta (contata), uno con senza_risposta → accettata (sì, non silenzio) e un caso sopra il mezzo (2/12 → 17).
- R-1101CRM-2 BASSA: «scritto a mano» raccoglie anche le riscritture di Opus e i testi corretti all'invio. Proposta: «testo riscritto o corretto (a mano o da Opus)», e correggere la docstring.
- R-1101CRM-3 BASSA: «% di sì» con un denominatore diverso da quello della dashboard. Va detto nell'uscita («su risposte e silenzi») e nella guida.
- R-1101CRM-4 COSMETICA:
  - superata dopo inviata non ha una colonna;
  - «1 inviati» al singolare;
  - nomi uguali per versioni diverse;
  - «d39» scritto a mano in NOMI_TESTI;
  - «nessun nome» ambiguo in `reports/crm/guida.md:63` (meglio «nessun nome di cliente»);
  - la decisione 44 in `reports/crm/decisioni.md` dice ancora «Da costruire»;
  - se la lettura fallisce esce «Nessun messaggio inviato finora».

**Rischi esplicitamente esclusi**
- Non ho lanciato il comando sul DB vero del Mac: i file del Mac non li ho letti, e secondo la decisione 43 quel CRM è vuoto.
- Non ho provato il DB `--demo`, per non creare file nel repo.
- Non ho rilanciato la suite del kernel: nessun file del kernel è toccato. Il filtro `-k crm` su `tests/test_unit_kernel.py` è a script e non dà un conteggio pytest.
- La dashboard non è toccata dal diff: l'ho letta solo come contesto per R-3.

**Memoria**: riga contatore #1101-CRM e due lezioni aggiunte in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md`, committate da sole con `scripts/commit_memoria_revisore.sh` (commit 632b60c2). L'indice dei 4 file resta intatto: hash del diff staged identico prima e dopo. Il numero #1101-CRM non collide (nei rami remoti esistono solo #1101-G e seguenti).

File utili:
- /home/user/Gas/modules/crm/resa.py
- /home/user/Gas/modules/crm/__main__.py
- /home/user/Gas/tests/test_unit_crm.py
- /home/user/Gas/reports/crm/guida.md
- /home/user/Gas/.claude/agents/memoria_revisore.md
- script dei mutanti: /tmp/claude-0/s/489192101350/scratchpad/sonde/mutanti.py

### Review #1102-CRM (secondo giro)

## VERDETTO: APPROVATO CON RISERVE

Review #1102-CRM, secondo giro dopo la #1101-CRM. Esito: si può committare. Resta una riserva BASSA (una frase all'operatore che può essere falsa) più note COSMETICHE: niente MEDIA né ALTA, quindi il merge autonomo esteso è possibile.

Diff staged in /home/user/Gas: 4 file, +200/−0. Base bf5f000b, HEAD 632b60c2 (base + memoria #1101). sha256 del diff staged (`scripts/hash_diff_staged.sh`): `dd49e96070d8ef24df64e5f3637d2a25fa5272a333201a69f98ce354b22b803a`, rimisurato dopo il commit della memoria e identico. `reports/crm/decisioni.md` è modificato ma non staged (va col fine-task): l'ho letto, la decisione 44 ora dice «Costruita il 26-12» e il testo è corretto. Letture fatte: CLAUDE.md sez. 5, reports/stato_progetto.md (Grep mirato), memoria_revisore.md.

**Elementi del diff esaminati**

1. `modules/crm/resa.py:94` — nuovo ramo «superata»: va nella colonna `superate`.
   - Rischio: una proposta passata da inviata a superata non tornava nella somma (era R-1101CRM-4).
   - Test via store `tests/test_unit_crm.py:6101`: (inviate, accettate, senza_risposta, superate, in_attesa) = (3, 1, 1, 1, 0). Il mutante «superata contata come in attesa» muore.
   - Esito: **ok**.
2. `modules/crm/resa.py:72-77` — docstring di `resa_testi` e conteggio sullo stato attuale.
   - Rischio: senza_risposta non coperta dai test (era R-1101CRM-1, mutante M2).
   - Lo stesso test fa inviata → senza_risposta e senza_risposta → accettata; ora M2 muore.
   - La docstring nomina ripristino, riscrittura a mano o da Opus e correzione all'invio, coerente con `modules/crm/store.py:1385`, `modules/crm/store.py:1341` e `modules/crm/scrittore.py:322`.
   - Esito: **ok**.
3. `tests/test_unit_crm.py:6128` — caso 2/12 → 17.
   - Rischio: arrotondamento per difetto non distinto (mutante M1). Ora M1 muore.
   - Esito: **ok**.
4. `modules/crm/resa.py:27` — `SCRITTO_A_MANO` diventa «testo riscritto o corretto (a mano o da Opus)».
   - Rischio: la stringa coincide con un modello vero? No: la regex `modules/crm/store.py:100` non ammette spazi. `nome_testo` la restituisce così com'è.
   - Il test `tests/test_unit_crm.py:6094` controlla anche «1 inviato,» al singolare.
   - Esito: **ok** (R-1101CRM-2 chiusa).
5. `modules/crm/resa.py:17-20` — `NOMI_TESTI` costruito da `VERSIONE_TESTI_APPROVATI`.
   - Import da `modules/crm/messaggi.py`: nessun giro di import, perché messaggi non importa resa.
   - Ordine dei livelli ancora giusto (livello 1 = testo 3, 2 = testo 1, 3 = testo 2, come in `reports/crm/proposta_whatsapp_upsell.md:59`).
   - Effetto collaterale: alla prossima versione dei testi i nomi «testo 3/1/2» passano da soli ai testi nuovi, senza un controllo che valgano ancora; le proposte d39 diventano «livello N (versione d39)».
   - Esito: **ok**, con nota cosmetica.
6. `modules/crm/resa.py:39-41` — versione nel nome dei modelli non approvati («presenta un amico, livello 2 (versione v1)»).
   - Prima due versioni dello stesso livello avevano lo stesso nome; ora no. Il mutante che toglie la versione muore.
   - Esito: **ok**.
7. `modules/crm/resa.py:104-106` e `reports/crm/guida.md:63` — intestazione e guida dicono che la percentuale «è più bassa del tasso di sì della dashboard».
   - La dashboard però calcola su tutti i testi insieme (`modules/crm/analisi.py:349`, accettate + rifiutate su tutte le proposte).
   - Controesempio: testo A con 9 sì e 1 no, testo B con 10 no. Riga A: 90%. Dashboard: 9/20 = 45%.
   - La disuguaglianza vale solo sullo stesso insieme di messaggi, non per un singolo testo.
   - Esito: **riserva BASSA** (R-1102CRM-1).
8. `modules/crm/resa.py:108-113` — uscita «% di sì su risposte e silenzi», «1 inviato», «superati» solo se più di 0.
   - Nessun dato personale: il test `tests/test_unit_crm.py:6096` cerca «+39» e «Cliente», presenti nei dati veri da `tests/test_unit_crm.py:4729`.
   - Esito: **ok**. Nessun test però fissa la dicitura nuova (mutanti M15 e M16 vivi) né il «solo se più di 0» (M13 vivo): nota cosmetica.
9. `modules/crm/__main__.py:621` — `cmd_testi_resa` invariato: sola lettura.
   - `_store` esce con un errore se il DB non si apre; `_leggi` non solleva mai eccezioni (`modules/crm/store.py:696`).
   - Esito: **ok** per §9. Resta il caso già dichiarato: se la lettura fallisce a DB aperto esce «Nessun messaggio inviato», come negli altri comandi di lettura.

**Test e mutanti**
- Suite CRM rilanciata su una copia coi file staged: 327 passati.
- 15 mutanti su `modules/crm/resa.py`: 10 uccisi (tra questi M1 e M2, vivi al giro prima).
- 5 vivi:
  - M4: ordine delle righe;
  - M5: nome del testo 2;
  - M13: superati mostrati sempre;
  - M15: dicitura «su risposte e silenzi» tolta;
  - M16: intestazione della R-3 tolta.

Wall of Shame: non applicabile (nessuna history, nessun modello, nessun tool). I guardrail della sez. 8 non sono toccati.

**Riserve**
- **R-1102CRM-1 BASSA**: la frase «quindi è più bassa del tasso di sì della dashboard» (`modules/crm/resa.py:105` e `reports/crm/guida.md:63`) può essere falsa per un singolo testo. Proposta: «si calcola diversamente dal tasso di sì della dashboard (che conta solo le risposte e tutti i testi insieme): i due numeri non si confrontano».
- **R-1102CRM-2 COSMETICA**:
  - M13, M15 e M16 vivi: la correzione della R-1101CRM-3 non è fissata da un test (basta un test con almeno 10 esiti che cerchi «su risposte e silenzi»);
  - M4 e M5 vivi;
  - `NOMI_TESTI` segue da solo una versione nuova dei testi senza un controllo che i nomi valgano ancora;
  - resta, dichiarato, «lettura fallita = Nessun messaggio inviato».

**Rischi esplicitamente esclusi**
- Non ho lanciato il comando sul DB vero del Mac: i file del Mac non li ho letti, e secondo la decisione 43 quel CRM è vuoto.
- Non ho provato il DB `--demo`, per non creare file nel repo.
- Non ho rilanciato la suite del kernel: nessun file del kernel è toccato.
- La dashboard non è toccata dal diff: l'ho letta solo come contesto per la R-1102CRM-1.

**Memoria**: riga contatore #1102-CRM e una lezione aggiunte in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md`, committate da sole con `scripts/commit_memoria_revisore.sh` (commit de16c52a). Prima c'era il commit 632b60c2 della #1101-CRM. L'indice dei 4 file resta intatto (hash identico) e `reports/crm/decisioni.md` resta non staged.

File utili:
- /home/user/Gas/modules/crm/resa.py
- /home/user/Gas/tests/test_unit_crm.py
- /home/user/Gas/reports/crm/guida.md
- /home/user/Gas/.claude/agents/memoria_revisore.md
- script dei mutanti: /tmp/claude-0/s/489192101350/scratchpad/sonde/mutanti2.py

### Review #1103-CRM (terzo giro, sul diff committato)

## VERDETTO: APPROVATO CON RISERVE

Review #1103-CRM, terzo giro dopo la #1102-CRM. La riserva BASSA della #1102 è chiusa; restano solo note COSMETICHE, quindi il merge autonomo esteso è possibile.

- Diff staged in /home/user/Gas: 4 file, +217/−0.
- Base bf5f000b; HEAD de16c52a (= base + memoria #1101 e #1102).
- sha256 del diff staged (`scripts/hash_diff_staged.sh`): `2bcfaa7fb857e567ff156ac9e9753ead9b15d2a1cc7061d3acbb8f4e63fb843b`. Rimisurato dopo il commit della memoria: identico.
- `reports/crm/decisioni.md` resta non staged (va col commit di fine-task).
- Letture fatte: CLAUDE.md sez. 5, reports/stato_progetto.md (Grep mirato), memoria_revisore.md.

**Cosa cambia rispetto al giro prima (confronto riga per riga)**

Ho confrontato i file staged con le copie della #1102:
- `modules/crm/resa.py`: cambia solo l'intestazione;
- `tests/test_unit_crm.py`: c'è un test in più;
- `modules/crm/__main__.py`: identico.

**Elementi del diff esaminati**

1. `modules/crm/resa.py:104-107` (intestazione dell'uscita): ora dice che la percentuale «si calcola diversamente dal «tasso di sì» della dashboard, che conta solo le risposte e tutti i testi insieme, quindi i due numeri non si confrontano».
   - Rischio esaminato: un confronto falso con la dashboard (era R-1102CRM-1).
   - Controprova: la dashboard calcola su tutti i testi insieme (`modules/crm/analisi.py:349`). La frase nuova resta vera anche col controesempio di prima (un testo al 90% contro un 45% globale).
   - Esito: **ok**, R-1102CRM-1 chiusa.
2. `reports/crm/guida.md:63`: stessa formulazione dell'uscita, coerente; mantiene «nessun nome di cliente» e la riga a parte per i testi riscritti o corretti. Esito: **ok**.
3. `tests/test_unit_crm.py:6133-6146` (nuovo test `test_resa_testo_con_abbastanza_esiti`).
   - Prepara 10 clienti (`tests/test_unit_crm.py:6137`), 3 sì e 7 silenzi; controlla «30% di sì su risposte e silenzi», la presenza di «non si confrontano» e l'assenza di «superati».
   - Rischio esaminato: la correzione della R-1101CRM-3 non era fissata da nessun test.
   - Con questo test muoiono M13 (superati mostrati sempre), M15 (dicitura «su risposte e silenzi» tolta) e M16 (intestazione tornata alla versione con «è più bassa»).
   - Esito: **ok**.
4. `modules/crm/resa.py:94` e `modules/crm/resa.py:109` (colonna superate, dicitura nell'uscita): invariati rispetto alla #1102, ora coperti dai test. Il mutante «superata contata come in attesa» muore. Esito: **ok**.
5. `modules/crm/__main__.py:621` (`cmd_testi_resa`): invariato, sola lettura. `_store` esce con un errore se il DB non si apre; `_leggi` non solleva mai eccezioni (`modules/crm/store.py:696`). Esito: **ok** per §9.

**Test e mutanti**
- Suite CRM rilanciata su una copia coi file staged: 328 passati.
- 15 mutanti su `modules/crm/resa.py`: 13 uccisi (al giro prima erano 10).
- 2 vivi: M4 (ordine delle righe) e M5 (nome del testo 2).

Wall of Shame: non applicabile (nessuna history, nessun modello, nessun tool). I guardrail della sez. 8 non sono toccati.

**Riserve**
- **R-1103CRM-1 COSMETICA** (residuo già dichiarato dal coordinatore):
  - M4 e M5 vivi;
  - `NOMI_TESTI` (`modules/crm/resa.py:17`) segue da solo una versione nuova dei testi, senza un controllo che i nomi «testo 3/1/2» valgano ancora;
  - se la lettura fallisce a DB aperto esce «Nessun messaggio inviato», come negli altri comandi di lettura.

**Rischi esplicitamente esclusi**
- Non ho lanciato il comando sul DB vero del Mac: i file del Mac non li ho letti, e secondo la decisione 43 quel CRM è vuoto.
- Non ho provato il DB `--demo`, per non creare file nel repo.
- Non ho rilanciato la suite del kernel: nessun file del kernel è toccato.
- La dashboard non è toccata dal diff: l'ho letta solo come contesto.

**Memoria**: riga contatore #1103-CRM aggiunta in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md` (nessuna lezione nuova), committata da sola con `scripts/commit_memoria_revisore.sh` (commit 90a8af91). La catena di commit della memoria in questo giro di review è 632b60c2 (#1101), de16c52a (#1102), 90a8af91 (#1103). L'indice dei 4 file resta intatto (hash identico) e `reports/crm/decisioni.md` resta non staged.

File utili:
- /home/user/Gas/modules/crm/resa.py
- /home/user/Gas/tests/test_unit_crm.py
- /home/user/Gas/reports/crm/guida.md
- /home/user/Gas/.claude/agents/memoria_revisore.md
- script dei mutanti: /tmp/claude-0/s/489192101350/scratchpad/sonde/mutanti2.py

### Review #1107-CRM (correzioni dopo bot e verifica esterna sulla #563)

## VERDETTO: APPROVATO CON RISERVE

Review #1107-CRM (PR #563, «resa dei testi»). Il diff staged ha 3 file (+68/−22): sha256 `a66a11c6972fc72e806e1f9f4f9e72810e2eca52b2f4c0fec496e0e2d0835cf0` con scripts/hash_diff_staged.sh, identico a inizio e fine review. Per resa.py indice e worktree coincidono, `git diff --staged --check` è pulito. Prima della review ho letto CLAUDE.md §5, la riga 132 di reports/stato_progetto.md e la mia memoria (#1101-#1103-CRM). Ho letto anche il commento integrale della verifica esterna (issuecomment-8110122537).

**Elementi del diff esaminati**
1. `modules/crm/resa.py:5` — la docstring descrive il limite: testo 3 a chi non ha «no» né silenzi recenti, testo 1 a chi ne ha uno, testo 2 a chi ne ha due o più. Rischio esaminato: che la mappatura sia falsa. Contro il codice è vera: `modules/crm/motore.py:255` calcola `livello = min(1 + len(negativi), 3)`, dove negativi sono le proposte rifiutate o senza risposta con `esito_il` sotto `finestra_insistenza_giorni`. La corrispondenza livello 1/2/3 = testo 3/1/2 vale con `modello_di` e con la riga 22 di resa.py. — ok
2. `modules/crm/resa.py:24` — i nomi dei testi indicano il gruppo che li riceve. Rischio: etichetta diversa dal codice. Le etichette corrispondono, ma i gruppi nei nomi non sono fissati da test (mutanti M7/M8 vivi). — riserva COSMETICA
3. `modules/crm/resa.py:120` — `Regole.da_env()` viene chiamato solo per la finestra. Rischi esaminati:
   - eccezione con un `.env` strano (§9): `_env_int` (`modules/crm/motore.py:51`) intercetta il ValueError, compreso il limite delle 4300 cifre, quindi non solleva;
   - cicli di import: resa importa motore, che importa analisi/messaggi/store, e nessuno di questi importa resa;
   - effetti all'import: motore definisce solo il logger e delle costanti.
   La finestra non si legge dall'env (`modules/crm/motore.py:83`), quindi vale sempre 90. Effetto collaterale: a ogni `testi-resa` ricalcola tutte le regole e può scrivere nel log avvisi su variabili che con la resa non c'entrano. — ok (nota cosmetica)
4. `modules/crm/resa.py:121` — l'intestazione dice «segnati come inviati» e nomina i due casi. Rischio: affermazione falsa. È vera:
   - `modules/crm/server.py:976` segna la proposta inviata e solo dopo restituisce il link wa.me;
   - `modules/crm/invio.py:682` lascia «inviata» quando l'esito è incerto.
   Caso raro non nominato: «di sicuro non partito, ma il ripristino è fallito» resta anch'esso inviata. — ok (nota cosmetica)
5. `modules/crm/resa.py:137` — accanto alla percentuale compare «N sì su M», e sotto 30 esiti «ancora molto incerta». Il calcolo è corretto: a 10 esiti e 30% l'intervallo di Wald al 95% è ±28 punti. Il denominatore però non è fissato dai test: il mutante `{r.inviate}` al posto di `{r.chiuse}` sopravvive, perché in entrambi i test inviate = chiuse. — riserva BASSA
6. `modules/crm/resa.py:36` — etichetta del modello NULL. Rischio: altri percorsi che azzerano il modello. Ho controllato tutti i chiamanti: `crea_proposta` la chiamano solo le righe 486 e 539 di motore.py, con il modello; NULL nasce solo dalle righe 1341 e 1416 di store.py e dalle righe precedenti alla colonna (`modules/crm/store.py:678`). — ok
7. `modules/crm/resa.py:88` — la docstring dice che le «superate» dopo l'invio oggi non nascono. Vero: le righe 445 e 459 di motore.py e `modules/crm/server.py:986` passano a superata solo le proposte da approvare. — ok
8. `tests/test_unit_crm.py:6153` — il test nuovo controlla che a 30 esiti l'avviso non compaia e che `finestra_giorni=45` arrivi nell'uscita. Uccide il mutante con `<=` e quello che ignora il parametro, ma non fissa il limite basso (soglia 11: mutante vivo). — riserva COSMETICA
9. `reports/crm/guida.md:63` — la guida ora contiene l'«Attenzione» sui gruppi, ma tiene ancora «**quale testo fa dire «sì» più spesso**» e «serve a scegliere il testo principale coi numeri». Sono proprio le due frasi che la verifica esterna ha segnato come FALSE, e due frasi dopo la guida stessa le contraddice. Le stesse parole sono nell'help della CLI, `modules/crm/__main__.py:32` e `modules/crm/__main__.py:718` (fuori dal diff). — riserva BASSA

**Prove eseguite**
- 329 test CRM verdi su una copia dell'indice (checkout-index nella scratchpad).
- 10 mutanti su resa.py: 6 uccisi (avviso sui gruppi, «segnati», parametro dei giorni, «≤30», accettate→rifiutate nel «sì su», «molto incerta»); 4 vivi (M1 denominatore, M2 soglia a 11, M7/M8 gruppi nei nomi).
- Dati personali: l'uscita contiene solo i nomi dei testi (dalla colonna `modello`, che scrive solo `modello_di`), conteggi e giorni. Nessun dato personale.
- Wall of Shame: niente history né tool LLM. Il monkeypatch di `resa_testi` nel test sostituisce una funzione interna e non simula l'output di un tool.

**Riserve**
- **R-1107CRM-1 BASSA**: in `reports/crm/guida.md:63` e nell'help (`modules/crm/__main__.py:32`, `:718`) restano le frasi «quale testo fa dire «sì» più spesso» e «serve a scegliere il testo principale coi numeri». Una nuova verifica probabilmente riaprirebbe la V-1. Consiglio di correggerle prima del commit: sono quattro righe di testo, e l'help sta in un file del perimetro.
- **R-1107CRM-2 BASSA**: il mutante M1 è vivo; serve un test con almeno una proposta in attesa e almeno 10 esiti, così che inviate ≠ chiuse.
- **R-1107CRM-3 COSMETICA**:
  - M2, M7 e M8 vivi;
  - «(decisione dell'operatore)» nell'uscita è ambiguo, la guida dice «da decidere»;
  - `Regole.da_env()` scrive nel log avvisi su variabili estranee;
  - «15-30 punti» è approssimato (a 10 esiti e 50% l'errore è ±31);
  - il caso raro «non partito ma ripristino fallito» non è un esito incerto.

**Rischi esplicitamente esclusi**
- Comando non eseguito sul DB vero del Mac: il CRM del Mac è vuoto e non ho toccato il Mac.
- Suite non CRM non rieseguite: il diff tocca solo la resa e i suoi test.
- Contenuto della review del bot (pullrequestreview-6518747980) non riletto: mi sono basato sul riassunto del chiamante e sul commento della verifica, che conferma la V-1.
- Il file reports/crm/decisioni.md non è staged e non è sotto review. L'ho solo guardato: è coerente col limite.

**Memoria**
- Riga #1107-CRM e due lezioni aggiunte (assegnazione delle varianti prima di approvare una metrica di confronto; grep di tutte le copie delle frasi segnate come FALSE).
- Committata da sola con scripts/commit_memoria_revisore.sh: commit `ae7b8a7d` sul ramo claude/nifty-galileo-3k7kbm, ora HEAD (prima era 023abe3d).
- Indice dei 3 file intatto, hash del diff staged invariato (`a66a11c6…`).

File rilevanti: /home/user/Gas/modules/crm/resa.py, /home/user/Gas/tests/test_unit_crm.py, /home/user/Gas/reports/crm/guida.md, /home/user/Gas/modules/crm/__main__.py, /home/user/Gas/.claude/agents/memoria_revisore.md

### Review #1108-CRM (secondo giro sulle correzioni)

## VERDETTO: APPROVATO CON RISERVE

Review #1108-CRM (PR #563, «resa dei testi», secondo giro dopo #1107-CRM). Base 8d0f7764, HEAD ae7b8a7d. Diff staged: 4 file, +83/−25; rispetto alla #1107 entra `modules/crm/__main__.py`. Lo sha256 del diff staged è `2cce10fec512f06c44b0d01bd66ab810c95ed43d00ed49da4d371d5d46d36217` (scripts/hash_diff_staged.sh), uguale a inizio e fine review. Indice e worktree coincidono per resa.py, __main__.py e test; `git diff --staged --check` è pulito. Rispetto alla versione che avevo revisionato in #1107, resa.py cambia solo in due righe.

**Elementi del diff esaminati**
1. `modules/crm/__main__.py:32` — riga d'uso «come rispondono i clienti a ciascun testo (solo conteggi; i testi vanno a gruppi diversi: non dice quale è migliore)». Rischio esaminato: che la frase falsa della V-1 resti nell'help. È tolta. Questa riga sta nella docstring del modulo, non nell'output di `--help`. — ok
2. `modules/crm/__main__.py:719` — aiuto del sottocomando passato ad argparse. Rischi: help rotto, frase falsa ancora presente. Ho eseguito `python -m modules.crm --help` sulla copia dell'indice: mostra la frase nuova, e `testi-resa --help` funziona. — ok
3. `modules/crm/resa.py:131` — «(da decidere con l'operatore)». Rischio: ambiguità sul fatto che la decisione sia già presa. Ora è chiaro. Non c'è un test che lo fissi: il mutante M11, che rimette «(decisione dell'operatore)», sopravvive. — riserva COSMETICA
4. `modules/crm/resa.py:141` — «può sbagliare anche di 30 punti». Rischio: numero sbagliato. Ordine di grandezza corretto: con il calcolo standard (Wald, 95%) a 10 esiti e 50% l'errore è circa ±31 punti, a 29 esiti circa ±18. — ok
5. `tests/test_unit_crm.py:6163` — il test nuovo (14 inviati, 3 sì, 4 no, 3 silenzi, 4 in attesa) si aspetta «3 sì su 10» e «4 in attesa». Rischio: che non fissi davvero il denominatore. Uccide M1 (`{r.inviate}`) e un secondo mutante che conta anche le attese (`{r.chiuse + r.in_attesa}`). — ok, R-1107CRM-2 chiusa
6. `tests/test_unit_crm.py:6077` — commento della sezione allineato («come rispondono i clienti a ciascun testo»). — ok
7. `reports/crm/guida.md:63` — titolo in grassetto «**come rispondono i clienti a ciascun testo**», tolto «serve a scegliere il testo principale coi numeri», resta l'«Attenzione» sui gruppi. La guida non si contraddice più. — ok, R-1107CRM-1 chiusa
8. Controllo di contesto: `git grep --cached` delle frasi segnate FALSE («fa dire «sì» più spesso», «testo principale coi numeri») le trova solo in due posti:
   - `reports/handoff.md:47`, il messaggio di commit di daafca88, che nel fine-task va riscritto come pianificato;
   - la memoria del revisore.
   In codice, test, guida e decisioni non ce ne sono più. — ok

**Prove eseguite**
- 330 test CRM verdi su una copia dell'indice (checkout-index nella scratchpad).
- 6 mutanti su resa.py: 2 uccisi (M1, M1b); 4 vivi (M2 soglia di «molto incerta» a 11, M7/M8 gruppi nei nomi dei testi, M11 «(decisione dell'operatore)»).
- Verifiche di #1107 ancora valide, perché resa.py cambia solo nelle due righe del punto 3 e 4:
  - nessun ciclo di import né effetto all'import di motore;
  - `Regole.da_env()` non può sollevare (§9);
  - nessun dato personale nell'uscita.
- Wall of Shame: niente history né tool LLM.

**Riserve**
- **R-1108CRM-1 COSMETICA** (residuo dichiarato di R-1107CRM-3):
  - mutanti M2, M7, M8 e M11 vivi;
  - avvisi di `Regole.da_env()` nel log per variabili estranee;
  - il caso raro «di sicuro non partito ma ripristino fallito» resta inviata senza essere un esito incerto;
  - la docstring di `modules/crm/resa.py:10` dice ancora «decisione dell'operatore». Il senso è corretto (la scelta spetta a lui), quindi va bene così.

R-1107CRM-1 e R-1107CRM-2 sono chiuse. Non restano riserve BASSE, MEDIE o ALTE da parte del revisore.

**Rischi esplicitamente esclusi**
- Titolo della PR (da cambiare via API) e handoff (da riscrivere nel fine-task): non sono nel diff e non li ho verificati.
- Comando non eseguito sul DB vero del Mac: il CRM del Mac è vuoto e non ho toccato il Mac.
- Suite non CRM non rieseguite: il diff tocca solo la resa, l'help della CLI e i loro test.
- Il file reports/crm/decisioni.md non è staged e non è sotto review.

**Memoria — serve un'azione tua**
- La riga #1108-CRM e una lezione (sul blocco del gate) sono scritte con Edit in /home/user/Gas/.claude/agents/memoria_revisore.md, ma **non sono committate**.
- L'hook del gate ha bloccato `bash scripts/commit_memoria_revisore.sh` perché `.claude/.review_ok` corrisponde ancora al diff precedente. Il blocco scatta su ogni comando Bash che contiene la parola del commit.
- Non ho creato il marcatore e non ho aggirato il blocco. Dopo questo verdetto lancia, nell'ordine:

```
bash scripts/segna_review_ok.sh
```

```
bash scripts/commit_memoria_revisore.sh
```

- L'indice dei 4 file è intatto e l'hash è invariato (`2cce10fe…`). HEAD è ancora ae7b8a7d (memoria #1107 committata).

File rilevanti: /home/user/Gas/modules/crm/resa.py, /home/user/Gas/modules/crm/__main__.py, /home/user/Gas/tests/test_unit_crm.py, /home/user/Gas/reports/crm/guida.md, /home/user/Gas/.claude/agents/memoria_revisore.md

### Review #1109-CRM (merge di main db9f6b12 nel ramo)

## VERDETTO: APPROVATO CON RISERVE

Review di merge #1109-CRM, PR #563. Merge in corso di origin/main db9f6b12 (#560 gabbia fetta 2b, #559 regole del secondo passaggio) in claude/nifty-galileo-3k7kbm. HEAD 5809714f, base 8d0f7764. Diff staged: 17 file, +1602/−316. sha256 del diff staged 051e0dc0422b…: misurato con scripts/hash_diff_staged.sh, uguale all'inizio e alla fine della review.

Letture fatte prima della review: CLAUDE.md (sez. 1, 5, 8, 10), reports/stato_progetto.md, memoria del revisore, regola 3 di reports/lavoro_parallelo.md.

**Esito in breve:** il codice di main non è alterato e la risoluzione dei conflitti è corretta. Le riserve riguardano solo reports/stato_progetto.md: due righe sono diventate vere solo dopo le 21:30 UTC, una riga di main è passata senza conflitto.

### Elementi del diff esaminati

1. `modules/gabbia/rete.py:24` — porta fissa 47821 del proxy, file nuovo della #560 — rischio: il merge altera il codice di main — **ok**. Ho confrontato il blob dell'indice con quello di origin/main per ognuno dei 15 file che main ha cambiato fuori dai log (gas.py, modules/gabbia/*, modules/web/proxy.py, scripts/gabbia/*, i test di gabbia e proxy, CLAUDE.md, fine-task.md, roadmap, storico, proposta_comandi_mac): sono tutti identici. `git diff --cached origin/main -- modules/ tests/ scripts/ CLAUDE.md .claude/ gas.py brains/ .github/` mostra solo modules/crm/resa.py, modules/crm/__main__.py, tests/test_unit_crm.py e la memoria.
2. `CLAUDE.md:26` — §3-E della #559 — rischio: ripresa la versione del ramo, che qui è uguale alla base — **ok**, l'indice ha la versione di main. Stesso controllo su `.claude/commands/fine-task.md:306`: **ok**.
3. `gas.py:7945` — riga «Gabbia Mac» del doctor (#560) — **ok**, uguale a main.
4. `modules/crm/resa.py:83` — `resa_testi` del ramo — rischio: codice della resa toccato dal merge — **ok**. resa.py, `modules/crm/__main__.py:719` e tests/test_unit_crm.py sono uguali a HEAD. I commit 66fce0ae e 5809714f, arrivati dopo la #1108-CRM, toccano solo reports/.
5. `.claude/agents/memoria_revisore.md:2781` — #1127-G messa dopo #1101-#1103-CRM — rischio: righe perse o doppie — **ok**. Le righe che l'indice aggiunge rispetto a main sono esattamente quelle aggiunte da base→HEAD (11). Quelle che aggiunge rispetto a HEAD sono esattamente quelle di base→main (17). Nessuna riga tolta.
6. Controlli meccanici — **ok**: `ls-files -u` vuoto, worktree uguale all'indice, `--check` pulito, nessun marcatore di conflitto. Test sull'export dell'indice con HOME finta: **577 passed, 2 skipped** (CRM 330 + gabbia 140 + proxy 107).
7. Contesto: `reports/stato_progetto.md:170`, `reports/stato_progetto.md:190`, `reports/stato_progetto.md:192` — **ok**.
   - Il blocco #560 è stato spostato intero: cambia solo il titolo e c'è una riga in più per il bot su 45f260da.
   - Ho riletto via API i due verdetti del bot: pullrequestreview-6518804112 sulla #560 (neutral, V-1 BASSA `_togli_resti`, V-2 COSMETICA LEGGIMI:105) e pullrequestreview-6536437048 sulla #559 (V-1 e V-2 BASSE, V-3 COSMETICA). Sono riportati fedelmente.
   - Il conteggio a tre vie conferma: tutte le righe di main e del ramo sono presenti, tranne quelle sostituite di proposito (intestazione, «fino a», riga corta #558 di main al posto della nostra lunga, riga della gabbia).
   - C'è una sola «Ultimo aggiornamento» e nessuna riga doppia.
   - I log scartati di main sono già coperti dallo stato: §0 e §7 della #559 (la sola decisione era il merge, quindi decaduta; nessuna riserva) e le tre «decisioni umane» della #560 (merge, elenco dei siti, installa.sh).
   - Nessuna PR mergiata resta tra le aperte.

### Riserve

- **R-1109CRM-1 BASSA** — stato del Mac superato (sonda di sola lettura sul Mac, lezione del 2026-12-27).
  - Reflog: ~/Gas è a **db9f6b12 dalle 21:35:11 UTC del 28-12** (`pull -q --ff-only origin main`).
  - `ps lstart`: bot Telegram e server voce riavviati nello stesso secondo. Ascolto e CRM non riavviati, ma il loro codice non cambia da f02bf36f a db9f6b12.
  - **Gabbia installata alle 21:36 UTC**: `/etc/sudoers.d/gas-gabbia`, `_gasprove` con uid 400, gruppo `gasgabbia` con gid 401. Lo registra la PR #565 di M1, aperta alle 21:37 UTC.
  - Lo stato in staging dice ancora il contrario in cinque punti: `reports/stato_progetto.md:120` («Sul Mac il codice è a f02bf36f… Manca la #556»), `reports/stato_progetto.md:115` e `reports/stato_progetto.md:118` (gabbia «da installare»), `reports/stato_progetto.md:341` («ora si può installare»), `reports/stato_progetto.md:355` ((a) pull a db9f6b12 ed (e) WARN finché non è installata).
  - Inoltre la #565 cambia la stessa riga della gabbia (`reports/stato_progetto.md:341`): il conflitto con il merge successivo è sicuro.
  - Correzione suggerita: scrivere in quella riga il testo **identico** a quello della #565, «- Gabbia dei comandi: FATTA il 28-12 (vedi «Fatti sul Mac»).», così le due modifiche non vanno in conflitto. Poi aggiornare le righe 115, 118, 120 e 355.
- **R-1109CRM-2 BASSA** — «PR aperte» non corrisponde all'API (`reports/stato_progetto.md:135`, `reports/stato_progetto.md:136`).
  - Manca la **#564** (`claude/mac-gabbia-fetta5`), aperta dal 27-12 alle 13:14 UTC. Mancava anche su main.
  - **#561 e #562 non sono in bozza**: ready_for_review il 27-12 alle 12:01 e alle 12:11 UTC. La parola «in bozza» viene da main.
  - La #565 è arrivata alle 21:37, dopo la vostra lettura delle 21:30.
- **R-1109CRM-3 COSMETICA** — `reports/stato_progetto.md:193`: la riga #558 in «Riserve aperte», arrivata da main senza conflitto, dice ancora «aspetta il «mergia» dell'operatore» e lascia V-1/V-2 del bot su cbe3b873 «alla chat CRM». `reports/stato_progetto.md:117` invece le dice già corrette. Sono due righe per la stessa PR, in parte doppie.

### Cosa NON ho verificato (e perché)

- Il comportamento della gabbia e del proxy su macOS: il codice di main non va rivisto nel merito.
- La CI sull'albero unito: il merge non è ancora committato.
- La suite del kernel e le altre suite intere: ho lanciato solo CRM, gabbia e proxy.
- Il contenuto dei log di sessione del ramo (handoff, ultimo_report, diff_sessione): vanno riscritti nel fine-task con il merge nei §2 e §3.
- Chi ha premuto merge su #559 e #560: l'API dà `merged_by` Gasss23 per entrambe, e da lì non si distingue l'operatore dal token dell'agente. «Merge dell'operatore» l'ho preso per buono.

### Memoria del revisore

- Ho scritto in coda a /home/user/Gas/.claude/agents/memoria_revisore.md la riga contatore #1109-CRM e una lezione: con una PR aperta che cambia la stessa riga dello stato, usare il testo identico; leggere `.draft` dall'API.
- Le due righe sono solo nel worktree, **non nell'indice**.
- Ho lanciato scripts/commit_memoria_revisore.sh: exit 0, warning in gas_debug.log «cannot do a partial commit during a merge». L'indice non è stato toccato: hash ancora 051e0dc0, HEAD 5809714f, MERGE_HEAD presente.
- Se metti la riga in staging prima del commit di merge, l'hash cambia. Altrimenti committala con lo script dopo il merge, come nelle #1104-#1106-CRM.

## §5 DELTA TEST DEL MOTORE

- CRM (`tests/test_unit_crm.py`): 321 → 330 passati, 9 sulla resa; base 8d0f7764, rieseguiti dopo il merge di main (330 passati; il revisore #1109-CRM: 577 passati con gabbia e proxy).
- Kernel e altre suite: nessun file toccato (`gas.py`, `brains/`, altri `modules/` invariati); li rifà la CI.

## §6 STATO CI

Run sul branch alla scrittura (`gh api actions/runs?branch=claude/nifty-galileo-3k7kbm`, le ultime 3):

```
52049692089 verifica-bot 5809714f completed success
52049690050 CI 5809714f completed success
52047591526 verifica-bot 66fce0ae completed success
```

Check-runs su 5809714f (terza testa della #563): `unit-suite` success, `handoff-check` success, `verifica-bot` success (APPROVATA con riserve, pullrequestreview-6518927624: due COSMETICHE). Su 66fce0ae: tutti e tre success. Su 023abe3d: `verifica-bot` failure (V-1 MEDIA, corretta in 6f215b95).

Mappatura dei commit: il merge di main (888e8f51), la memoria #1109 e il commit di fine-task che contiene questo handoff non hanno ancora una run alla scrittura (partono col push). In locale, dopo il merge: 330 test CRM passati.

## §7 RISERVE APERTE

- R-1108CRM-1 COSMETICA (resa): mutanti vivi su soglia «molto incerta», gruppi nei nomi e «da decidere»; avvisi estranei di `Regole.da_env()` nel log; caso raro «non partito ma ripristino fallito».
- Secondo giro su 66fce0ae, bot (pullrequestreview-6518853007) e verifica esterna (https://github.com/Gasss23/Gas/pull/563#issuecomment-8110659088): V-1 BASSA corretta; COSMETICHE aperte: «1 superati», «30 punti» vicino ai 29 esiti, mutanti vivi («forse non sono partiti», «due o più», soglia, ordine).
- R-1103CRM-1 COSMETICA (resa): mutanti vivi sull'ordine delle righe e sul nome del testo 2; `NOMI_TESTI` segue da solo una versione nuova dei testi senza un controllo che «testo 3/1/2» valgano ancora; lettura fallita a DB aperto = «Nessun messaggio inviato» (come gli altri comandi di lettura).
- #557 V-1 BASSA (prima riga dello script di Invio fuori dal blocco degli errori «sicuri»): aperta, direzione sicura.
- Bot sulla #558 su cbe3b873 (pullrequestreview-6518678143): V-1 BASSA e V-2 COSMETICA corrette in questa PR.
- Bot (pullrequestreview-6518747980) e verifica esterna (https://github.com/Gasss23/Gas/pull/563#issuecomment-8110122537) su 023abe3d: tutte corrette in questo giro (review #1107-CRM e #1108-CRM); il confronto alla pari dei testi resta una decisione dell'operatore.
- Review di merge #1109-CRM: R-1109CRM-1 BASSA (Mac a db9f6b12 con la gabbia installata, scritto nello stato), R-1109CRM-2 BASSA (#564 e #565 tra le aperte, #561/#562 non in bozza), R-1109CRM-3 COSMETICA (riga #558 superata): corrette nel fine-task.
- Bot sulle teste delle PR di altre chat entrate con il merge di main: #560 (pullrequestreview-6518804112: V-1 BASSA, V-2 COSMETICA) e #559 (pullrequestreview-6536437048: V-1 e V-2 BASSE, V-3 COSMETICA), riportate nello stato.
- Restano quelle nello stato.

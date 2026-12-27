# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-26/27 — «resa dei testi» del CRM (decisione 44) e #558 mergiata (chat CRM)

---

## §0 DECISIONI UMANE RICHIESTE

1. **Merge di questa PR**: dopo il viaggio dell'operatore («il resto lo facciamo domani», 27-12).
2. **Prova sul numero dell'operatore** (`invio-prova` a invio spento) quando è al Mac.
3. **Dati per il CRM** (il CRM del Mac è vuoto): servizi e clienti col consenso.
4. **Controllo dell'esperto** sulla frase del testo 3, **backup di WhatsApp**, **`--attendi`**, **idea 2** (lista preparata da sola con avviso su Telegram), **cifre CPA**.

---

## §1 SCOPE & ESITO FETTE

- **Fetta 1 — Resa dei testi** (decisione 44): `modules/crm/resa.py`, comando `testi-resa`, 7 test, guida: `FATTA`.
- **Fetta 2 — #558 mergiata** (8d0f7764, «mergia se verde» dell'operatore, dopo tre merge di main nel ramo con review #1104-#1106-CRM): `FATTA`.
- **Fetta 3 — Note del bot sulla #558 su cbe3b873**: V-1 BASSA (prossimo passo 8 «non ancora data») e V-2 COSMETICA (date) corrette nello stato: `FATTA`.

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |   6 +++++
 modules/crm/__main__.py            |   8 +++++++
 modules/crm/resa.py                | 116 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
 reports/bacheca.md                 |   1 +
 reports/crm/decisioni.md           |   2 +-
 reports/crm/guida.md               |   1 +
 reports/diff_sessione.md           |  19 ++++++++--------
 reports/handoff.md                 | n/d
 reports/stato_progetto.md          |   9 ++++----
 reports/ultimo_report.md           |  41 ++++++++++++++--------------------
 tests/test_unit_crm.py             |  92 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
```

NB: regola «n/d» — il conteggio di `reports/handoff.md` non è misurabile al momento della scrittura; riga di totale tolta. Base: 8d0f7764 (main dopo il merge della #558).

## §3 GIT LOG --ONELINE (sessione)

```
f8df0142 chore(revisore): memorie delle review #1101-#1103-CRM (resa dei testi), riportate dal ramo locale in ordine di numero
9dd450f8 docs(crm): decisione 44, resa dei testi costruita
daafca88 feat(crm): resa dei testi — quale testo fa dire «sì» più spesso (decisione 44)
```

NB: il commit di fine-task che contiene questo file non compare, per costruzione. La resa è stata scritta e revisionata il 26-12 su un ramo locale (base bf5f000b, testa della #558 di allora) e portata qui dopo il merge della #558: il commit del codice ha lo stesso diff staged revisionato in #1103-CRM (sha256 2bcfaa7f…, identico byte per byte perché main non ha toccato quei file); le righe di memoria delle tre review sono riportate in un commit a parte, in ordine di numero.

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

## §5 DELTA TEST DEL MOTORE

- CRM (`tests/test_unit_crm.py`): 321 → 328 passati, 7 nuovi sulla resa; rilanciati anche sulla base 8d0f7764.
- Kernel e altre suite: nessun file toccato (`gas.py`, `brains/`, altri `modules/` invariati); li rifà la CI.

## §6 STATO CI

Run sul branch alla scrittura (`gh api actions/runs?branch=claude/nifty-galileo-3k7kbm`, le ultime 3):

```
52042821954 verifica-bot cbe3b873 completed success
52042820805 CI cbe3b873 completed success
51980099139 verifica-bot 1c2d3625 completed success
```

Sono le run della testa cbe3b873 della #558 (mergiata in 8d0f7764): `unit-suite`, `handoff-check` success, `verifica-bot` neutral. Il ramo è ripartito da main 8d0f7764 dopo il merge: i commit di questa PR (resa, decisione 44, memoria, fine-task) non hanno ancora una run alla scrittura (partono col push e con l'etichetta `verifica`). In locale: 328 test CRM passati sulla base 8d0f7764.

## §7 RISERVE APERTE

- R-1103CRM-1 COSMETICA (resa): mutanti vivi sull'ordine delle righe e sul nome del testo 2; `NOMI_TESTI` segue da solo una versione nuova dei testi senza un controllo che «testo 3/1/2» valgano ancora; lettura fallita a DB aperto = «Nessun messaggio inviato» (come gli altri comandi di lettura).
- #557 V-1 BASSA (prima riga dello script di Invio fuori dal blocco degli errori «sicuri»): aperta, direzione sicura.
- Bot sulla #558 su cbe3b873 (pullrequestreview-6518678143): V-1 BASSA e V-2 COSMETICA corrette in questa PR.
- Restano quelle nello stato.

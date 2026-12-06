# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-04/06 — ramo `claude/mani-voce-firma` (PR #435): la #438 (H1, H3, H4, H6 della 5ª revisione) è mergiata nel ramo il 5-12 (19abf235) e main 51c9828f (#437) è stato portato dentro il 6-12. Mani alla voce: riserve della prima, seconda, terza, quarta e quinta revisione di sicurezza indipendente sulla #435 (firma dei COMANDO e della RICHIESTA), riallineata con main 078a32af

---

## §0 DECISIONI UMANE RICHIESTE

1. Prima di accendere F5 (piano §7, passo 0): regola «Restrict updates» su main con bypass solo per un attore dedicato. Senza, vale il limite V-1: la firma ferma gli errori di un esecutore che segue il prompt; un esecutore ingannato può mergiare da solo qualunque PR con i check verdi; la barriera è il ruleset.
2. Merge della PR #435 (https://github.com/Gasss23/Gas/pull/435): 5ª revisione di sicurezza: SICURA CON RISERVE, solo basse (https://github.com/Gasss23/Gas/pull/435#issuecomment-7400445973); M1 la chiede all'operatore; tocca la macchina del bot (neutral), decide l'operatore.
3. Dopo il merge, sul Mac, una volta: `python gas.py firma-chiavi` e PR con la chiave pubblica in `modules/sviluppo/chiave_comandi.pub` (aggiornando il test che oggi la vuole assente).
4. R-908MV-1 (bassa): bacheca fuori da MACCHINA_BOT: decide l'operatore.

---

## §1 SCOPE & ESITO FETTE

- **Firma Ed25519 dei COMANDO (2/12)**: `FATTA` — 5b58f6b7 (#911-MV → #913-MV APPROVATO).
- **Chiave privata fuori dalla portata del modello**: `FATTA` — fbfba968 (#914-MV APPROVATO).
- **Riserve di bot e verifica esterna sulla #435 (2/12)**: `FATTA` — 605ff7e5 (#915-MV).
- **Merge di main 3c720957**: `FATTA` — e9481b20 (#919-MV).
- **Revisione di sicurezza indipendente, V-1…V-7 (4/12)**: `FATTA` — 1be1c7cc (#920-MV → #921-MV APPROVATO CON RISERVE), 7ab7095a (piano, R-921MV-1).
- **Runner del kernel rosso per la firma della RICHIESTA (T100a, T100d)**: `FATTA` — 5a33dfbb (#923-MV APPROVATO CON RISERVE): il test usa una chiave di prova come sul Mac.
- **Seconda revisione di sicurezza indipendente, N-1…N-4 (4/12)**: `FATTA` — d21569ec (#924-MV BOCCIATO per un aggiramento di N-1 → #925, #926, #927-MV APPROVATO CON RISERVE, chiuse via via R-924MV-1/2, R-925MV-1/2, R-926MV-1).
- **Terza revisione di sicurezza indipendente, F1…F5 e note (4/12)**: `FATTA` — 32e9d69d (#928-MV APPROVATO CON RISERVE → R-928MV-1 chiusa → #929-MV APPROVATO).
- **Quarta revisione di sicurezza indipendente, G1…G4 e note (4/12)**: `FATTA` — 6d76be75 (#930-MV APPROVATO CON RISERVE → R-930MV-1/2 chiuse → #931-MV APPROVATO).
- **Verifica esterna su 1d4745cd, V-1 (filtro G4 troppo largo: email/ e html/ bloccate)**: `FATTA` — 8746aa74 (#932-MV APPROVATO).
- **Quinta revisione di sicurezza (4/12), solo testo sulla #435**: `FATTA` — H1, H2, H3, H5 nel LIMITE del piano §7 e della PR; H1, H3, H4, H6 requisiti da chiudere prima della chiave pubblica (piano §7 passo 0bis, PR separata); descrizione della PR aggiornata.
- **H1, H3, H4, H6 della quinta revisione (PR separata, ramo `claude/mani-voce-no-ricontrollo`)**: `FATTA` — a468c572 (#933-MV BOCCIATO per R-933MV-1 → #934-MV APPROVATO CON RISERVE → R-934MV-1 chiusa → #935-MV APPROVATO).
- **Merge di main 24acdd1a (#441 CRM) per il nuovo conflitto**: `FATTA` — 47259292 (#938-MV APPROVATO); verdetto del bot sulla #441 portato in stato_progetto (regola 3).
- **Merge di main 51c9828f (#437 CRM a 12) per il conflitto segnalato dal bot su 19abf235**: `FATTA` — 92e48e40 (#936-MV APPROVATO CON RISERVE → R-936MV-1 chiusa → #937-MV APPROVATO); riserve finali della #437 e della verifica esterna #438 portate in stato_progetto (regola 3).
- **Merge di main 078a32af (#436)**: `FATTA` — ecdf080c (#922-MV APPROVATO CON RISERVE; R-922MV-1 chiusa nello stato con il commit di fine-task).

---

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md  |   42 +++++++++++++++
 .claude/esecutore_richieste.md      |   20 +++++--
 gas.py                              |    7 +++
 modules/gate/gate.py                |   32 +++++++++++
 modules/sviluppo/cassetta.py        |  700 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++-----------------
 modules/sviluppo/chiave_comandi.pub |    3 ++
 modules/sviluppo/esecutore.py       |  241 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++----------------
 modules/sviluppo/esiti.py           |  147 ++++++++++++++++++++++++++++++++++++++++++++++++--
 modules/sviluppo/firma.py           |  323 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
 modules/sviluppo/richieste.py       |   33 ++++++++++++
 modules/telegram/bot.py             |    4 +-
 reports/bacheca.md                  |    2 +
 reports/diff_sessione.md            |   32 ++++++-----
 reports/handoff.md                  | n/d
 reports/mani_voce_piano.md          |   18 ++++---
 reports/stato_progetto.md           |    9 ++--
 reports/ultimo_report.md            |   61 ++++++++++++++++-----
 tests/test_unit_cassetta.py         |  817 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++------------
 tests/test_unit_esecutore.py        |  575 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++-------------
 tests/test_unit_gate.py             |   24 +++++++++
 tests/test_unit_kernel.py           |   27 ++++++++--
```

NB: regola «n/d» — il conteggio di `reports/handoff.md` non è misurabile mentre lo si scrive; tolta la riga di totale. Base: merge-base con origin/main (24acdd1a).

## §3 GIT LOG --ONELINE (sessione)

```
4d7017e3 chore(revisore): memoria review #938 — APPROVATO
47259292 Merge di origin/main (24acdd1a, #441 CRM) nel ramo della firma (#435); verdetto del bot sulla #441 in stato_progetto (review #938-MV)
ee8f4943 docs(fine-task): #435 — bacheca (verifica-bot ripartito), §6/§7 dell'handoff allineati, etichette (bot su cacec244: V-1, V-2, V-3)
cacec244 docs(fine-task): report e handoff della #435 — merge di main 51c9828f, riserve della #437 e della #438 (verdetti #936–#937-MV, riemessi per il gate B)
d7da3f73 chore(revisore): memoria review #937 — APPROVATO
92e48e40 Merge di origin/main (51c9828f, #437 CRM a 12) nel ramo della firma (#435); riserve della #437 e della verifica esterna #438 in stato_progetto (review #936-MV, #937-MV)
19abf235 Merge pull request #438 from Gasss23/claude/mani-voce-no-ricontrollo
f52d21ea docs(fine-task): report e handoff — H1, H3, H4, H6 della quinta revisione #435 (verdetti #933–#935-MV)
a468c572 fix(sviluppo): quinta revisione di sicurezza #435 — NO difesi per coppia, riscritti anche senza stato, un avviso all'ora, SHA ricordati 30 giorni
20bf69db chore(revisore): memoria review #935 — APPROVATO
030ece3d chore(revisore): memoria review #934 — APPROVATO CON RISERVE
8aee6a68 chore(revisore): memoria review #933 — BOCCIATO
78fbb31c docs(piano): quinta revisione di sicurezza #435 — LIMITE con H1, H2, H3, H5; H1, H3, H4, H6 requisiti prima della chiave pubblica
37630b8d docs(fine-task): report e handoff della #435 — verifica esterna V-1 chiusa (verdetto #932-MV)
8746aa74 fix(gate): le ombre di G4 bloccano solo i file di codice, email/ e html/ restano scrivibili (verifica esterna #435 V-1, review #932-MV)
bd080cfd chore(revisore): memoria review #932 — APPROVATO
1d4745cd docs(fine-task): report e handoff della #435 — quarta revisione di sicurezza chiusa (verdetti #930–#931-MV)
6d76be75 fix(sviluppo): quarta revisione di sicurezza #435 — un NO ferma sempre, versione nuova detta, 16 cifre di SHA, ombre al livello 3
5b7602a5 chore(revisore): memoria review #931 — APPROVATO
81754cc9 chore(revisore): memoria review #930 — APPROVATO CON RISERVE
34c31bb1 docs(fine-task): report e handoff della #435 — terza revisione di sicurezza chiusa (verdetti #928–#929-MV)
32e9d69d fix(sviluppo): terza revisione di sicurezza #435 — codice casuale per il mergia, NO su tutte le richieste e ricontrollato
6920fe03 chore(revisore): memoria review #929 — APPROVATO
4d892773 chore(revisore): memoria review #928 — APPROVATO CON RISERVE
89faab48 docs(fine-task): handoff della #435 — stato CI e notizia in bacheca
6c11b20c docs(bacheca): verifica-bot in startup_failure su tutte le PR dal 4/12
9296cfdb docs(fine-task): report e handoff della #435 — seconda revisione di sicurezza chiusa (verdetti #924–#927-MV)
d21569ec fix(sviluppo): seconda revisione di sicurezza #435 — il «mergia» vale per la versione letta, l'esecutore lavora solo sul testo firmato, niente domanda né merge senza RICHIESTA firmata, il NO dopo un MERGIA si scrive (review #924–#927-MV)
c65e3d0e chore(revisore): memoria review #927 — APPROVATO CON RISERVE
ecd5c3b8 chore(revisore): memoria review #926 — APPROVATO CON RISERVE
1b0ae4fa chore(revisore): memoria review #925 — APPROVATO CON RISERVE
f6451965 chore(revisore): memoria review #924 — BOCCIATO
674239b5 docs(fine-task): report e handoff della #435 — riserve della revisione di sicurezza chiuse, main 078a32af portato dentro (verdetti #920–#923-MV)
5a33dfbb test(kernel): T100 con una chiave di prova, la richiesta si firma come sul Mac (revisione di sicurezza #435 V-2, review #923-MV)
222bc961 chore(revisore): memoria review #923 — APPROVATO CON RISERVE
678f92fa chore(revisore): memoria review #922 — APPROVATO CON RISERVE
ecdf080c Merge di origin/main (078a32af, #436 icona del CRM) nel ramo della firma (#435) (review #922-MV)
7ab7095a docs(piano): limite sulle richieste detto giusto (R-921MV-1)
1be1c7cc fix(sviluppo): riserve della revisione di sicurezza #435 — richiesta firmata, il NO vince, id dell'ESITO nella firma, merge legato al ramo della richiesta, conferma a voce del merge, stato della cassetta al livello 3, limite riscritto (review #920-MV, #921-MV)
c69efe53 chore(revisore): memoria review #921 — APPROVATO CON RISERVE
29778557 chore(revisore): memoria review #920 — APPROVATO CON RISERVE
0e234a3b docs(fine-task): report e handoff della #435 riallineata con main 3c720957 (verdetto #919-MV); R-919MV-1 chiusa nello stato
8aa05a56 chore(revisore): memoria review #919 — APPROVATO CON RISERVE
e9481b20 Merge di origin/main (3c720957, #419–#421 mergiate) nel ramo della firma (#435); verdetti finali della #421 portati in stato_progetto (review #919-MV)
c2e0b592 docs(fine-task): report e handoff — riserve di #435 chiuse (verdetto #915-MV)
605ff7e5 fix(sviluppo): la cassetta non dice «Fatto» se l'esecutore ignorerebbe il comando (bot #435 V-1/V-2, verifica esterna #435 V-2, #915-MV)
713719f6 chore(revisore): memoria review #915 — APPROVATO CON RISERVE
63e4e0cd docs(fine-task): handoff — verdetto #914-MV
d6540321 docs(fine-task): report — chiave privata fuori dalla portata del modello
fbfba968 test(sviluppo): la chiave privata dei COMANDO è fuori dalla portata del modello anche senza sandbox (richiesta di M1, #914-MV)
eb6dd8d1 chore(revisore): memoria review #914 — APPROVATO
6b0fe026 docs(fine-task): handoff — firma Ed25519 dei COMANDO (verdetti #901–#913-MV)
098ed239 docs(fine-task): report — firma Ed25519 dei COMANDO e riallineamento #419–#421
5b58f6b7 feat(sviluppo): firma Ed25519 dei COMANDO dell'operatore al posto dei due login diversi; python gas.py firma-chiavi (decisione del 2/12)
840eca40 chore(revisore): memoria review #913 — APPROVATO
b722e6bc chore(revisore): memoria review #912 — APPROVATO CON RISERVE
95dfbe69 chore(revisore): memoria review #911 — APPROVATO CON RISERVE
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione.

## §4 VERDETTO DEL REVISORE (per commit motore)

- 5b58f6b7: #911-MV, #912-MV e #913-MV (giri sullo stesso diff staged).
- fbfba968: #914-MV. 605ff7e5: #915-MV. e9481b20 (merge di main 3c720957): #919-MV.
- 1be1c7cc: #920-MV e #921-MV (secondo giro sullo stesso diff staged, dopo la correzione di R-920MV-2).
- ecdf080c (merge di main 078a32af): #922-MV. 5a33dfbb (test del kernel): #923-MV.
- d21569ec: #924-MV (BOCCIATO), poi #925, #926 e #927-MV sullo stesso diff staged corretto.
- 32e9d69d: #928-MV e #929-MV (secondo giro sullo stesso diff staged, dopo la correzione di R-928MV-1).
- 8746aa74: #932-MV.
- 47259292 (merge di main 24acdd1a): #938-MV.
- 92e48e40 (merge di main 51c9828f): #936-MV e #937-MV (secondo giro sullo stesso merge staged).
- a468c572 (ramo `claude/mani-voce-no-ricontrollo`): #933-MV (BOCCIATO), #934-MV e #935-MV sullo stesso diff staged corretto.
- 6d76be75: #930-MV e #931-MV (secondo giro sullo stesso diff staged, dopo la correzione di R-930MV-1/2).

## VERDETTO: APPROVATO CON RISERVE

Review #911-MV. Diff staged sul ramo claude/mani-voce-firma: 9 file, +540/−52. Ho letto CLAUDE.md §5, stato_progetto e la memoria. Ho eseguito i test di esecutore, cassetta, esiti, verifica_bot e telegram_voce: 1070 verdi, compresa la guardia sugli import della #428.

**Elementi del diff esaminati**
- `modules/sviluppo/firma.py:133` — `verifica` lega la firma a repo (in minuscolo), issue, comando, PR, SHA dell'ultimo ESITO, `quando` e nonce. Tutto è dentro un try e risponde sempre (False, motivo). Rischio esaminato: riuso su un'altra issue, su un'altra PR con lo stesso SHA o su un altro repo. Esito: ok, coperto da tests/test_unit_esecutore.py:479 e seguenti.
- `modules/sviluppo/firma.py:149` — il nonce si registra prima della verify. Rischio esaminato: una copia dello stesso comando conta due volte, oppure un nonce viene «bruciato» da un comando falso. Esito: ok. Per bruciare un nonce l'attaccante dovrebbe postare prima di un nonce che non può ancora conoscere (generato con `secrets`); una copia postata dopo viene scartata.
- `modules/sviluppo/firma.py:155` — finestra di tempo: dopo l'ESITO, al massimo 5 minuti nel futuro, entro 7 giorni. Rischio esaminato: un comando firmato prima dell'ESITO e incollato dopo. Esito: ok, testato.
- `modules/sviluppo/esecutore.py:228` — senza chiave pubblica non si mergia niente. Oggi `modules/sviluppo/chiave_comandi.pub` ha solo commenti, quindi nessun merge. Il file sta nel perimetro (`modules/`) e in MACCHINA_BOT (test dedicato). Esito: ok, fail-closed.
- `modules/sviluppo/esecutore.py:248` — vengono scartati i v1 non firmati, i comandi di un login diverso (solo con login diversi) e le firme non valide; il motivo resta in `motivo`. Un NO firmato ferma il MERGIA. Rischio esaminato: con login uguali un comando scritto dall'esecutore vale. Esito: ok, senza la chiave privata non può firmare.
- `modules/sviluppo/cassetta.py:871` — prima firma, poi prenota: senza SHA o senza chiave risponde «Operazione negata», senza prenotare né scrivere. Nel log va solo il tipo dell'eccezione, quindi niente chiave nei log. Esito: ok. Il repo firmato (cassetta) e quello verificato (esecutore) vengono dalla stessa variabile `GAS_RICHIESTE_REPO`.
- `modules/sviluppo/esiti.py:338` — `leggi_comando_firmato` vuole il formato esatto: ogni campo una volta e nessuna riga in più. Un commento modificato dopo la firma viene rifiutato (testato). Esito: ok.
- `gas.py:7362` — il sottocomando `firma-chiavi` si lancia solo da riga di comando: nessun tool del modello lo raggiunge. Esito: ok.
- Nel diff non ci sono caratteri Cf (controllo con unicodedata) né parole di gravità maiuscole.

**Riserve (tutte basse, da tracciare in stato_progetto.md)**
1. I nonce si raccolgono solo dai COMANDO dopo l'ultimo ESITO. Se l'esecutore riscrive un ESITO con lo stesso sha e ricopia dopo di esso un MERGIA firmato prima, l'unica difesa è `quando ≥ created_at` del nuovo ESITO, cioè l'orologio del Mac contro quello di GitHub. Il danno è basso: è la stessa issue, PR e sha che l'operatore aveva già autorizzato. Rinforzo economico: riempire `nonce_visti` con i nonce di tutti i COMANDO v2 della issue.
2. In `modules/sviluppo/firma.py:82`, `genera_chiavi` fa `chmod 700` su qualsiasi cartella indicata da `GAS_FIRMA_CHIAVE` (es. `/tmp/k` porta a chmod di `/tmp`, oppure a un traceback se non è tua). Non controlla nemmeno che il percorso sia fuori dal repo. `main` non intercetta le eccezioni, quindi il comando umano può finire con un traceback. Correzione: fare chmod solo sulla cartella appena creata, rifiutare i percorsi dentro il repo, mettere un try in `main`.
3. Il test tests/test_unit_cassetta.py:1428 verifica che la chiave pubblica sia assente: diventerà rosso nella PR che aggiunge la chiave vera, e va aggiornato lì (scriverlo nel piano §7).

**Rischi esclusi (non verificati)**
- Se la sessione dell'esecutore sostituisce `chiave_comandi.pub` nel proprio checkout locale, la firma non lo copre. È lo stesso livello di fiducia di una modifica locale a esecutore.py: la firma impedisce all'esecutore di scrivere un COMANDO valido, non lo protegge da chi riscrive i file locali. Va dichiarato come limite.
- Non ho verificato se `run_command`/bwrap sul Mac riesce a leggere `~/.config/gas/comandi_ed25519`. Ho controllato solo che `read_file` è confinato da `_safe_path`. Il sandbox reale si vede solo sul Mac.
- Il comportamento reale sul Mac (umask, Telegram, chiave vera) non è riproducibile qui.

La memoria è aggiornata (riga #911-MV più una lezione sugli insiemi di nonce) e committata in 95dfbe69 con `scripts/commit_memoria_revisore.sh`. Il diff staged del motore non l'ho toccato.

## VERDETTO: APPROVATO CON RISERVE

Review #912-MV, secondo giro sul diff staged di claude/mani-voce-firma. Il verdetto #911-MV (APPROVATO CON RISERVE) è già stato consegnato e resta valido per il primo giro. I test di esecutore, cassetta, esiti, verifica_bot e telegram_voce passano (1073). Nel diff non ci sono caratteri Cf né parole di gravità maiuscole.

**Elementi del diff esaminati**
- `modules/sviluppo/esecutore.py:249` — R-911MV-1: i nonce dei COMANDO v2 scritti prima dell'ultimo ESITO finiscono in `nonce_visti`. Ho controllato se una copia di un comando vecchio vale ancora dopo un ESITO nuovo con lo stesso SHA quando l'orologio del Mac è avanti. Ho scritto una sonda temporanea, poi rimossa: comando con `quando` dopo il nuovo ESITO e postato prima di esso, poi ricopiato dopo. Col fix viene rifiutato con «nonce già usato»; senza il fix la sonda fallisce, cioè il merge passa. Esito: ok, la correzione funziona.
- `tests/test_unit_esecutore.py:594` — è il test di regressione di R-911MV-1. Ho controllato se fallisce senza il fix: con le righe del fix neutralizzate passa lo stesso. Il comando vecchio ha `quando` 30 minuti fa, prima del nuovo ESITO (20 minuti fa), quindi lo ferma già il controllo sul tempo, e l'asserzione accetta anche «fuori tempo». Esito: riserva bassa.
- `modules/sviluppo/firma.py:79` — R-911MV-2: il percorso viene risolto con `resolve()` (quindi anche i symlink) e rifiutato se sta dentro il repo, prima di scrivere qualsiasi cosa. Esito: ok, testato in `tests/test_unit_esecutore.py:603`.
- `modules/sviluppo/firma.py:85` — mkdir e chmod 700 si fanno solo se la cartella non esisteva, quindi una cartella che c'era già (es. /tmp) non viene toccata. Esito: ok, il test controlla che i permessi 755 restino.
- `modules/sviluppo/firma.py:176` — `main` ha un try e stampa un messaggio invece del traceback. Il testo dell'eccezione contiene al più il percorso, mai i byte della chiave. Esito: ok, testato in `tests/test_unit_esecutore.py:613`.
- `gas.py:2701` (contesto, non toccato) — conferma che il bwrap di `run_command` monta tmpfs su /home e /root su Linux. Il limite sul Mac resta dichiarato nel piano §7.

**Riserva (bassa)**
- R-912MV-1: rafforzare il test a `tests/test_unit_esecutore.py:594`. Firmare il comando vecchio con `minuti_fa=10` e metterne il `created_at` prima del nuovo ESITO (caso «orologio del Mac avanti»), poi asserire solo `"nonce già usato" in motivo`. Così il test fallisce se si toglie il fix.

**Rischi esclusi**
- La sezione §7 del piano (`reports/mani_voce_piano.md`, fuori dal diff staged) non l'ho riletta. Mi fido della descrizione: è un report, non motore.
- Comportamento del sandbox e della chiave sul Mac reale: non riproducibile qui.

Memoria aggiornata (riga #912-MV più una lezione sui test con asserzioni in OR) e committata in b722e6bc. Il diff staged e il working tree non sono stati toccati: il file di sonda è stato rimosso e la mutazione su esecutore.py ripristinata dal backup.

## VERDETTO: APPROVATO

Review #913-MV, terzo giro sul diff staged di claude/mani-voce-firma. R-912MV-1 è chiusa: il test ora va rosso senza il fix.

**Elementi del diff esaminati**
- `tests/test_unit_esecutore.py:594`: il comando vecchio è firmato «10 minuti fa» ma postato 30 minuti fa, prima del nuovo ESITO (20 minuti fa). La copia sta dopo il nuovo ESITO e l'asserzione (riga 603) accetta solo «nonce già usato». Ho controllato che il test non passi grazie al vecchio controllo sul tempo: il `quando` del comando viene dopo il nuovo ESITO, quindi quel controllo non lo ferma. Esito: ok.
- `modules/sviluppo/esecutore.py:249`: il fix che mette in `nonce_visti` i nonce dei comandi scritti prima dell'ultimo ESITO. Mutazione: ho sostituito l'`add` con `pass`, il test di R-911MV-1 è andato rosso (1 failed), poi ho ripristinato il file dal backup. Col fix tests/test_unit_esecutore.py dà 89 passed. Tu scrivi 90: forse li hai contati in un'altra esecuzione, comunque nessun test fallisce. Esito: ok.

**Rischio escluso**: in questo giro ho rieseguito solo tests/test_unit_esecutore.py. Il resto del diff staged è invariato rispetto a #912, dove i test di esecutore, cassetta, esiti, verifica_bot e telegram_voce davano 1073 verdi. Restano i limiti dichiarati nel piano §7: il checkout dell'esecutore si può riscrivere, e sul Mac la chiave privata va tenuta illeggibile ai comandi del modello.

Memoria aggiornata (riga #913-MV) e committata in 840eca40. Lo stato del diff staged e del working tree è lo stesso di prima della mutazione.

## VERDETTO: APPROVATO

Review #914-MV. Diff staged su claude/mani-voce-firma (PR #435): un solo test nuovo, +17 righe. Il test passa e nel diff non ci sono caratteri Cf. Non va aperta la riserva media che M1 temeva: oggi il codice garantisce che il modello non legge `~/.config/gas/`.

**Elementi esaminati**
- `tests/test_unit_cassetta.py:1433`: il test fissa che l'allowlist della shell è vuota e che `_safe_path` rifiuta il percorso della chiave in tre forme: assoluto, con `../` ripetuti, relpath. Ho controllato se fissa il controllo giusto: sì, perché tutte le letture e le scritture passano da lì (punto sotto). Esito: ok.
- `gas.py:2518`: `_safe_path` fa `resolve` (symlink compresi), confina alla root prima della denylist ed è fail-closed sulle eccezioni. Ho seguito chi lo usa: `read_file` e i quattro strumenti nativi passano da `_risolvi_lettura` (gas.py:3100), che usa `_file_rel_root` e quindi `_safe_path`. `cerca_testo` ricontrolla ogni file visitato (gas.py:3226). `write_file` passa da `_file_rel_root`. Esito: ok.
- `gas.py:1704`: con l'allowlist vuota `run_command` viene tolto dallo schema degli strumenti e il kernel lo nega. Esito: ok.
- `brains/claude_cli.py:572` (contesto): `claude -p` gira con `--tools ""`. Esito: ok.

**Altri strumenti controllati, come chiedevi**
- CRM e scrittore: nessuno ha strumenti propri o un'altra invocazione di `claude` con strumenti.
- Sottofondo: lancia un kernel figlio con gli stessi strumenti, quindi lo stesso recinto.
- Notte: usa il cervello forte con `--tools ""`; nessuna invocazione di `claude` con strumenti attivi.
- `modules/web`: non è collegato ai tool del kernel (nessun riferimento da gas.py) e `_valida_url` accetta solo http e https, niente `file://`.
- `manutenzione`: azioni fisse a enum, nessun percorso dal modello; quelle che cambiano Gas passano dalla firma.

**Rischi esclusi**
- `aggiorna_gas` (git pull + pip install) potrebbe eseguire codice arrivato su main. Non l'ho esaminato: richiede un merge su main e la firma dell'operatore, quindi esce dal perimetro della chiave.
- Un hard link alla chiave creato dentro il repo da un umano non è coperto dal test. Il modello non può crearlo: `write_file` crea solo file normali.
- Il Mac reale (sandbox assente, permessi) non è verificabile qui.

Memoria aggiornata (riga #914-MV) e committata in eb6dd8d1.

## VERDETTO: APPROVATO CON RISERVE

Review #915-MV del diff staged su claude/mani-voce-firma (PR #435). Sono 5 file del motore (cassetta, esecutore, firma e i due test), con 126 righe aggiunte e 7 tolte. Ho letto CLAUDE.md, stato_progetto.md (sezione mani-voce e firma) e la memoria. Nel diff non ci sono slicing della history né output dei tool simulati. Il cap delle 10 iterazioni e `_get_window` non sono toccati.

Elementi esaminati:

- `modules/sviluppo/cassetta.py:872` — `problema_chiavi()` viene chiamata prima di prenotare e di firmare. Se c'è un problema la cassetta risponde «Operazione negata» e la domanda resta viva. Nel log finisce solo il motivo, tagliato a 60 caratteri, senza percorsi. Rischio esaminato: la domanda viene consumata in silenzio. Il test che vuole la `.pub` assente torna rosso col mutante senza il controllo (`h.scritti` non vuoto), e lo stesso test verifica che la domanda resti viva. — ok
- `modules/sviluppo/firma.py:132` — `problema_chiavi`: tre blocchi distinti (la libreria mancante con ImportError, la privata, il confronto delle chiavi pubbliche in Raw). Restituisce sempre un testo o None, quindi è fail-closed: in ogni caso diverso dal «tutto a posto» la risposta è un diniego. Rischio esaminato: un'eccezione che scappa. Il primo import intercetta solo ImportError: un errore di altro tipo durante l'import (libreria nativa rotta) uscirebbe dalla funzione. Lo prende comunque il try/except Exception esterno di `rispondi_merge` (`modules/sviluppo/cassetta.py:917`), quindi non c'è crash. Il «Mai eccezioni» del docstring è un po' troppo forte. — riserva cosmetica
- `modules/sviluppo/firma.py:199` — tolleranza `t < dopo - ANTICIPO_MAX` verso il passato. Rischio esaminato: un comando firmato prima dell'ESITO e incollato dopo. Ogni COMANDO v2 già pubblicato prima dell'ultimo ESITO ha il nonce in `nonce_visti` (`modules/sviluppo/esecutore.py:249`), quindi una copia la ferma il nonce, come garantisce il test della #913. Nella finestra di 5 minuti entrano solo le firme mai pubblicate, e quelle esistono solo nella memoria della cassetta sul Mac, che prenota un solo comando per domanda. Gli altri casi:
  - un NO entrato così blocca il merge, cioè sbaglia dalla parte sicura;
  - un MERGIA vale solo per lo stesso repo, issue, PR e SHA;
  - se l'ESITO nuovo ha righe RISERVA, `propone_merge` è falso e non si mergia.

  Il residuo è accettabile: lo stesso SHA può essere mergiato anche se il testo dell'ESITO nuovo è diverso. Il mutante senza `- ANTICIPO_MAX` fa diventare rosso `test_tolleranza_orologio_anche_verso_il_passato_bot_435_v1`. — ok
- `modules/sviluppo/firma.py:108` — `_privata` fa resolve() e rifiuta un file dentro il repo anche in lettura. Il mutante con `if False` fa diventare rosso il test. Il file temporaneo creato dal test in `modules/sviluppo/` viene tolto nel `finally`, e dopo l'esecuzione non ne è rimasto nessuno. — ok
- `modules/sviluppo/esecutore.py:414` — la traccia «chiave pubblica» in `non_ora`. Non è ridondante: `decidi_merge` esce prima (`modules/sviluppo/esecutore.py:229`) senza la parola «ignorato». Il mutante senza la condizione fa diventare rosso il test nuovo. — ok
- `tests/test_unit_cassetta.py:34` — la fixture `env` sostituisce `firma.CHIAVE_PUBBLICA` col monkeypatch. Rischio esaminato: nasconde il test che vuole la `.pub` del repo assente. Non lo nasconde: `test_chiave_pubblica_del_repo_oggi_assente_quindi_niente_merge` (`tests/test_unit_cassetta.py:1471`) non usa `env`, e in conftest nessuna fixture autouse tocca `CHIAVE_PUBBLICA`. C'è anche `tests/test_unit_esecutore.py:605`, che fissa il percorso reale. — ok
- `tests/test_unit_cassetta.py:1461` — il test senza cryptography controlla bene la cassetta, ma per `main` asserisce solo il codice di uscita 1. Un mutante senza il ramo `except ImportError` di `main` (`modules/sviluppo/firma.py:214`) passerebbe lo stesso, perché il ramo generico restituisce anch'esso 1. Manca un controllo con capsys sul testo «cryptography». — riserva cosmetica

Esecuzione: `tests/test_unit_esecutore.py` più `tests/test_unit_cassetta.py` danno 254 test verdi. I tre mutanti fatti a mano sono tutti rossi e dopo ho ripristinato i file: il diff staged è invariato.

Riserve (entrambe cosmetiche, da tracciare in stato_progetto.md):
1. R-915MV-1: il test di `main` senza cryptography non controlla il messaggio, quindi il ramo ImportError di `main` non è coperto da un test che morde.
2. R-915MV-2: il docstring «Mai eccezioni» di `problema_chiavi` è troppo forte. Un errore all'import che non sia ImportError esce dalla funzione; oggi lo prende il try esterno di `rispondi_merge`.

Rischio escluso: non ho verificato il comportamento reale sul Mac con cryptography davvero assente o rotta, né con orologi sfasati davvero tra il Mac e il runner dell'esecutore. In dev non si riproduce: l'ho simulato solo con `sys.modules` e con i timestamp dei test. Non ho rilanciato le suite `esiti`, `verifica_bot` e `telegram_voce` (il dato dei 1080 test verdi è dell'agente).

Memoria: ho scritto la riga contatore #915-MV e una lezione, poi ho committato con `scripts/commit_memoria_revisore.sh` (713719f6). File: /home/user/Gas/.claude/agents/memoria_revisore.md

## VERDETTO: APPROVATO CON RISERVE

Review #919-MV: merge in corso di origin/main 3c720957 (con #419, #420 e #421 mergiate) nel ramo claude/mani-voce-firma (PR #435, HEAD c2e0b592). Il merge-base è 0fc98ea5, cioè la head vecchia della #421.

**Elementi esaminati**
- `modules/sviluppo/esecutore.py:195` — `prima_presa` e, a `modules/sviluppo/esecutore.py:203`, il `log.warning` della issue saltata, dentro il try per issue. Rischio: che il merge abbia perso le cosmetiche della #421 o il try della #420. Esito: ok. Il blob nell'indice è uguale a HEAD (0e6c0fd2). Main ha questo file uguale alla base (149ca6c2), quindi non c'è stato nessun merge automatico del contenuto: la tua frase «merge automatici di esecutore.py» non è precisa, ma il risultato è giusto. Lo stesso vale per firma.py, la .pub, esiti.py, cassetta.py, `.claude/esecutore_richieste.md` e i due test: tutti uguali a HEAD, e main non li tocca dalla base.
- `gas.py:7540` — il ramo `firma-chiavi`. Rischio: un merge automatico sbagliato in un file che main ha cambiato molto. Esito: ok. `git diff --cached origin/main -- gas.py` mostra solo le 3 righe della firma.
- `tests/test_unit_esecutore.py:461` (con caplog, assert «issue saltata» a :466) e `tests/test_unit_cassetta.py:1379` (tetto letto da `_tetto_giorno()`). Rischio: test della #421 persi. Esito: ok, ci sono tutti e due. Sui 3 file esecutore, cassetta ed esiti ho 355 passed; il working tree è uguale all'indice.
- `reports/mani_voce_piano.md:219` — «V-1: CHIUSA dalla #428» al posto del vecchio «aperta e fuori da questa chat». Esito: ok. Il blocco della firma a :191 e il passo 1bis non contraddicono il resto. Il test citato esiste (`tests/test_unit_cassetta.py:1471`). Restano frasi datate già presenti su main, non portate da questo merge: «M1 domattina» (:195, :174) e il passo 1 «Mergiare in ordine #415…» (:196). Sono cosmetiche, da ripulire in una fetta futura.
- `reports/stato_progetto.md:30` — la riga nuova con i verdetti finali della #421. L'ho confrontata con `gh api …/pulls/421/reviews` (bot su 5a52e2fc, 04:42:09Z) e `…/issues/421/comments` (verifica esterna su 5a52e2fc, 04:43:06Z).
  - Bot V-1, V-2 e V-3: giuste, compresa la nota #906-MV su stderr.
  - Verifica esterna V-1, V-2 e V-3: giuste.
  - CI su 5a52e2fc: unit-suite, handoff-check e verifica success, verifica-bot neutral. Quindi «poi verde» è vero.
  - Esito: riserva, vedi R-919MV-1 sotto.
- `.claude/agents/memoria_revisore.md` — l'unione è senza perdite: nessuna riga di main o di HEAD manca dall'indice. Diff contro main: solo #911…#915-MV con le loro lezioni.
- Riserve della #421 (contesto, handoff di main §0 e §7): R-908MV-1 c'è (stato :27); la parte «ingresso solo list» della bot #420 V-2 c'è (stato :29); bot #419 V-2 c'è (stato :28); ve #417 V-2 e V-3 restano nella riga :407 di main, che il merge non tocca. Nessuna riserva persa.

**Riserve**
- **R-919MV-1 (bassa)**: `reports/stato_progetto.md:30` dice che nella copia della verifica esterna «la suite completa dà 34 falliti, gli stessi di `tests/test_unit_web_browser.py`». Questa frase non sta in nessun commento né review della #421: sul 5a52e2fc la verifica esterna ha rilanciato solo esecutore e cassetta (221 passed). La verifica su fc693d14 parla di 1 fallito in voice_server e di una suite completa non conclusa. Correzione: togliere la frase, oppure citarne la fonte vera.
- **Cosmetica**: frasi datate del piano già presenti su main (:174, :195, :196), vedi sopra.

**Rischio escluso**: non ho rilanciato la suite completa né telegram_voce e verifica_bot. Per i 1237 passed mi fido del tuo dato; io ho rifatto solo esecutore, cassetta ed esiti. La logica della firma non l'ho rivista nel merito: è uguale a HEAD, già passata da #911–#915-MV. Il comportamento reale dell'esecutore su GitHub e sul Mac non è verificabile da qui.

**Memoria**: riga #919-MV e una lezione aggiunte in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md`. Come chiesto, NON sono in stage (stato `MM`: l'indice tiene la versione del merge). Non ho lanciato `commit_memoria_revisore.sh` perché il merge è in corso e mi hai chiesto di lasciarla fuori dallo stage.

## VERDETTO: APPROVATO CON RISERVE

Review #920-MV del diff staged su claude/mani-voce-firma (PR #435, 12 file, +693/−127), fetta di sicurezza. Prima della review ho letto CLAUDE.md, la sezione «Finding aperti» di reports/stato_progetto.md, la memoria del revisore e il verdetto integrale della revisione di sicurezza (commento 7396424848).

Metodo: ho letto tutto il diff. Ho scritto uno script di prove che genera due coppie di chiavi Ed25519 vere con `firma.genera_chiavi` nello scratchpad e lancia 34 casi su `scegli_richiesta`, `decidi_merge` e `controlli_pr`. Ho rilanciato esecutore e cassetta: 286 passed. Ho controllato `gate.livello_scrittura` e `_deny_part` sui tre file di stato. La chiave pubblica è vuota sul ramo (0 righe oltre ai commenti) e il file non esiste su main.

**Elementi del diff esaminati**

- `modules/sviluppo/esecutore.py:137` — `richiesta_firmata`, controllo V-2: si prende una issue solo con una RICHIESTA firmata valida. Ho provato i bypass con chiavi vere:
  - RICHIESTA copiata su un'altra issue, anche con lo stesso titolo e lo stesso corpo: rifiutata («RICHIESTA firmata per un'altra issue»).
  - Numero nel commento riscritto: firma non valida.
  - Corpo modificato, titolo con uno spazio in più, CRLF: rifiutate (impronta diversa).
  - Altro repo, altra chiave: firma non valida.
  - Login diversi con RICHIESTA scritta da un altro login: rifiutata.
  - Chiave pubblica assente: nessuna richiesta vale.
  - Un'issue creata da altri con una RICHIESTA copiata da un'issue vera non passa: con login diversi la ferma il filtro sul creatore dell'issue; con login uguali la ferma il numero dentro il messaggio firmato, perché nessuno può scegliersi il numero di una issue.
  - Esito: ok, ma vedi R-920MV-1.
- `modules/sviluppo/richieste.py:212` — firma subito dopo la creazione, con titolo e corpo presi dalla risposta della creazione (non riletti dopo: chi modifica la issue nel frattempo rompe l'impronta). Se la firma non riesce: «Successo parziale … NON firmata» (`modules/sviluppo/richieste.py:223`), mai eccezioni. Esito: ok.
- `modules/sviluppo/esecutore.py:307` — il NO vince (V-4). Bloccano il merge: un NO non firmato, un NO firmato con un'altra chiave, un NO per un'altra PR, un NO con righe in più. Un NO scritto prima dell'ultimo ESITO non blocca, come previsto. Non bloccano (non sono «leggibili»): un NO preceduto da testo o scritto in minuscolo. Gas però scrive sempre il formato esatto, quindi non è un buco.
  - Il NO non apre un altro buco: può solo fermare un merge. Togliere un NO vero non porta a un merge, perché a quel NO non corrisponde nessun MERGIA. Un ESITO nuovo azzera il NO, ma richiede un nuovo «mergia» dell'operatore firmato sull'id del nuovo ESITO.
  - Esito: ok.
- `modules/sviluppo/firma.py:282` — tolto il limite all'indietro sull'ora (V-5). Prove:
  - Comando copiato dopo un ESITO nuovo: rifiutato («non risponde all'ultimo ESITO»).
  - Id dell'ESITO sbagliato o scritto con zeri davanti («0100»): rifiutati.
  - Firma di 6 giorni fa con l'id giusto: accettata. È corretto: l'id si conosce solo dopo che l'ESITO esiste, e Gas firma solo id letti da commenti veri. Il messaggio contiene anche issue, PR e SHA.
  - Più di 10 minuti nel futuro o più di 8 giorni fa: rifiutate. Doppione con lo stesso nonce: ignorato.
  - Non cambiare versione del formato va bene: v2 non è mai stato in uso (la chiave pubblica è vuota e su main il file non esiste).
  - Esito: ok.
- `modules/sviluppo/esecutore.py:358` — V-6, il merge legato alla richiesta.
  - Passa: `claude/richiesta-10-x` da `Gasss23/Gas` per la richiesta 10.
  - Rifiutate: richiesta-1 contro 10, 10 contro 1, ramo senza il trattino finale, fork `evil/Gas`, `gasss23/gas` minuscolo (GitHub restituisce il nome con le maiuscole giuste, quindi qui si sbaglia solo dalla parte sicura), `neutral`, richiesta passata come `True`.
  - Il flusso legittimo non si blocca: il prompt (`.claude/esecutore_richieste.md:54`) fa già usare all'esecutore il ramo `claude/richiesta-<N>-...`.
  - Esito: ok.
- `modules/sviluppo/cassetta.py:723` — la conferma a voce (V-7) firma il testo SALVATO al momento della domanda, non il «sì». Un nuovo «mergia M» consuma la domanda precedente. Un altro mittente, un ritardo oltre il minuto o una risposta diversa da «sì» non fanno niente (test alla riga 1540 di tests/test_unit_cassetta.py). Non si può confermare un comando diverso da quello chiesto. Esito: ok, ma vedi R-920MV-2.
- `gas.py:2530`, `modules/gate/gate.py:136` e `modules/gate/gate.py:338` — V-3. Livello 3 anche con `sub/../` e con le maiuscole. `_deny_part` confronta senza badare a maiuscole, trattini e spazi. Esito: ok.

**Riserve**

- **R-920MV-1 bassa** — La firma della RICHIESTA prova chi l'ha creata, non che valga ancora. Lo stato aperta/chiusa, l'etichetta «annullata» e i commenti PRESA/ESITO non sono firmati. Con login uguali, chi ha il token può:
  - togliere «annullata» e riaprire una richiesta annullata dall'operatore (anche una creata dal modello ingannato e annullata nei 30 minuti);
  - cancellare PRESA ed ESITO di una richiesta finita e farla ripartire.

  Serve già un esecutore ingannato o un token dell'account, quindi rientra nel LIMITE V-1 e non blocca. Va però scritto nel piano §7 accanto a V-2, così «zero modi di aggirarlo» non viene letto come vero per le richieste. La chiusura vera è il passo 0 (attore dedicato) o login diversi.
- **R-920MV-2 bassa** — `modules/sviluppo/cassetta.py:949`: quando non trova la domanda, `merge_a_voce` chiama `rispondi_merge(testo)` solo per avere il messaggio di diniego. `rispondi_merge` però rifà la ricerca, e `controlla_esiti` gira in un altro thread (modules/telegram/bot.py:594). Se la domanda si apre proprio in quell'istante, il vocale viene firmato senza «sì». La finestra è minima e non la controlla un attaccante, ma è un percorso senza conferma. Correzione di una riga: restituire direttamente il testo del diniego.
- **Nota cosmetica** — Se l'operatore modifica la issue su GitHub (anche solo un refuso), la richiesta non parte più. Il motivo compare solo nel campo `motivo` dell'esecutore, non arriva all'operatore. È un fail-closed corretto, ma silenzioso.

**Cosa NON ho verificato**

- Che GitHub restituisca il corpo della issue identico byte per byte tra la risposta della creazione e le letture successive (nessun CRLF o spazio normalizzato). Non è riproducibile qui senza il repo privato delle richieste. Se GitHub cambiasse il corpo, le richieste vere non partirebbero (fail-closed, nessun buco), ma F5 non funzionerebbe: va provato al primo uso reale.
- Il runner completo del kernel e le suite gate, esiti, telegram_voce e richieste: le hai lanciate tu (1840 passed), io ho rilanciato solo esecutore e cassetta.
- La trascrizione reale di Whisper e il bot Telegram in esecuzione sul Mac.

Memoria: riga #920-MV e due lezioni aggiunte in /home/user/Gas/.claude/agents/memoria_revisore.md, committate con `scripts/commit_memoria_revisore.sh` (commit 29778557, solo quel file; il diff staged è rimasto intatto). Lo script delle prove è in /tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/prova/av.py.

## VERDETTO: APPROVATO CON RISERVE

Review #921-MV, secondo giro sul diff staged di claude/mani-voce-firma (PR #435). Il verdetto #920-MV resta valido per tutto il resto.

**Cosa ho esaminato nel diff**

1. `modules/sviluppo/cassetta.py:953`: se la domanda manca, `merge_a_voce` ora restituisce `_non_chiesto(pr)` e non chiama più `rispondi_merge`. Il rischio era un altro percorso che firma senza «sì». Esito ok:
   - l'unico ramo che passa da `rispondi_merge` è quello dopo `CONFERME.metti`, che richiede il «sì» (`conferma_annullo`);
   - il ramo `except` restituisce solo un diniego;
   - il chiamante `modules/telegram/bot.py:1121` concatena con `or` dopo `conferma_annullo`/`annulla_a_voce` e non ha ricadute su `rispondi_merge` (quella resta solo sul canale scritto, `modules/telegram/bot.py:1005`, come deciso per V-7).
2. `tests/test_unit_cassetta.py:1587`: il test nuovo r920mv_2. Il rischio era un test che resta verde anche col vecchio codice. Esito ok, prova fatta: ho rimesso temporaneamente `return rispondi_merge(testo, root, adesso=adesso)` nel ramo e il test diventa rosso (1 failed). Diventa rosso in modo indiretto: l'`AssertionError` del finto `rispondi_merge` viene preso dall'`except Exception` di `merge_a_voce`, che risponde «errore interno» invece di «Non ti ho chiesto». Ho poi ripristinato il file (nessuna differenza nel working tree). Esecutore + cassetta: 287 passed.
3. `reports/mani_voce_piano.md:194`: il LIMITE del piano esteso a R-920MV-1. Il rischio era un testo che non dice il vero. Esito riserva:
   - Corretto rispetto al codice: lo stato aperta/chiusa e l'etichetta `annullata` non sono firmati (`modules/sviluppo/esecutore.py:194`); PRESA ed ESITO valgono solo se presenti (`modules/sviluppo/esecutore.py:202`), quindi cancellandoli la richiesta riparte; la firma della RICHIESTA non scade (`modules/sviluppo/firma.py:235`); una issue modificata finisce solo in `scartate` e quindi nel `motivo` dell'esecutore, nessun ESITO sulla issue.
   - Non vera la frase finale «Lo chiudono il passo 0 o due login diversi»: vedi R-921MV-1.

**Riserve**

- **R-921MV-1, gravità bassa**: in `reports/mani_voce_piano.md:194` la frase «Lo chiudono il passo 0 o due login diversi» non regge.
  - Con due login diversi l'esecutore ha comunque `access: push` sul repo delle richieste (passo 2 del piano). Quindi può ancora togliere `annullata`, riaprire la issue e cancellare i propri commenti PRESA/ESITO.
  - Il passo 0 impedisce solo che la ripartenza finisca in un merge senza un MERGIA firmato nuovo; il lavoro riparte comunque (sessione, PR).
  - Proposta: «Il passo 0 impedisce che finisca in un merge senza un MERGIA firmato nuovo; la ripartenza del lavoro resta possibile a chiunque abbia scrittura sul repo delle richieste.»
- Nota cosmetica (non serve una riserva a sé): cancellare i PRESA aggira anche il tetto di 2 al giorno, che si conta proprio dai PRESA. Si può aggiungere alla stessa frase.

**Cosa NON ho verificato**

- Il comportamento reale su GitHub: permessi effettivi del token dell'esecutore sulle etichette e sulla cancellazione dei commenti con `access: push`. Non riproducibile qui; l'ho dedotto dai permessi standard di GitHub.
- Il flusso vocale end-to-end su Telegram (trascrizione Groq, dialogo vero).
- Il resto del diff oltre ai due punti cambiati, già coperto da #920-MV.

**Memoria**: riga #921-MV e una lezione aggiunte in /home/user/Gas/.claude/agents/memoria_revisore.md, committate con `scripts/commit_memoria_revisore.sh` (commit c69efe53).

## VERDETTO: APPROVATO CON RISERVE

Review #922-MV, 2026-12-04. È il merge in corso, non ancora committato, di origin/main 078a32af (PR #436, icona del CRM) nel ramo claude/mani-voce-firma (PR #435, HEAD 7ab7095a, merge-base 3c720957). Prima della review ho letto CLAUDE.md §5, reports/stato_progetto.md (le parti sul CRM e sulla regola 3) e la coda della memoria del revisore.

**Elementi esaminati (diff dell'indice contro origin/main)**

- `modules/crm/server.py:58` — la rotta `/apple-touch-icon.png` nella mappa STATICI. Rischio esaminato: un blob preso dal lato sbagliato. Gli oggetti nell'indice coincidono con MERGE_HEAD per tutti e 7 i file del CRM: server.py, index.html, apple-touch-icon.png, guida.md, icona_crm.png, installa.sh, test_unit_crm.py. `tests/test_unit_crm.py` dà 226 passed, come nel §5 dell'handoff di main. Esito: ok.
- `scripts/crm/installa.sh:146` — la chiamata `osascript -l JavaScript` racchiusa in `if !`. È il blob di main, uguale byte per byte. Esito: ok.
- `modules/sviluppo/firma.py:282` e `modules/sviluppo/esecutore.py:137` — i file della firma. Rischio esaminato: un contenuto di main finito nel ramo. Main non tocca modules/sviluppo, gas.py, gate, bot.py né i test della firma dopo la base. I 13 file che differiscono solo per il nostro lato sono tutti uguali a HEAD, report compresi. Esito: ok.
- `reports/stato_progetto.md:9` — l'unione automatica. Rischio esaminato: righe perse. Per ciascun lato ho controllato ogni riga aggiunta rispetto alla base: sono tutte nell'indice. Nessuna riga tolta da un lato è ricomparsa. Non ci sono marcatori di conflitto. Contro MERGE_HEAD il diff è solo le nostre 2 righe (`reports/stato_progetto.md:31` sulla #421 e la riga sulla firma). La riga 9 copre il §0 dell'handoff di main (installa.sh sul Mac, togliere e riaggiungere l'icona sull'iPhone) e il §7 (non provato su Mac e iPhone, R-920CRM-1, le quattro cosmetiche). Esito: riserva (R-922MV-1).
- `.claude/agents/memoria_revisore.md:1964` — l'unione della memoria. #919-CRM (riga 1964) e #920-CRM (riga 1966) stanno prima delle nostre #919–#921-MV. Lo stesso controllo riga per riga sui due lati non trova perdite. Esito: ok.

**R-922MV-1 (bassa)**
- La regola 3 non è completa. La frase «le riserve della #436 sono già nello stato di main» vale per le riserve del revisore, ma il verdetto finale del bot sull'head della #436 non è portato. Quel verdetto (head cfccab7a) è APPROVATO CON RISERVE, check neutral, con una V-1 COSMETICA: nel §1 dell'handoff c'è «Gas CRM» invece di «CRM Gas». Il bot l'ha pubblicato come review, non come commento: si legge con `gh api repos/Gasss23/Gas/pulls/436/reviews`. Non ci sono commenti della verifica esterna sulla #436.
- La riga `reports/stato_progetto.md:9` dice ancora «da mergiare al «mergia»», ma la #436 è stata mergiata il 2-12 (078a32af).
- Correzione: aggiungere una riga «Verdetti finali sulla #436 (MERGIATA il 2-12, 078a32af; head cfccab7a), portati al merge di main nella #435» con V-1 cosmetica e CI verde (unit-suite e handoff-check success), e aggiornare la riga 9.

**Rischio escluso:** non ho rilanciato la suite completa. Oltre ai 2127 test dichiarati dall'agente ho girato solo test_unit_crm. Non ho verificato nemmeno il comportamento reale di osascript su macOS, che qui non si può riprodurre. Non ho rivisto nel merito il codice della firma: è già coperto dalle review #920/#921-MV, e qui ho controllato solo che i blob fossero fedeli.

**Memoria**
- Ho aggiunto in coda a /home/user/Gas/.claude/agents/memoria_revisore.md la riga #922-MV e una lezione. Il file è lasciato NON in stage, come richiesto.
- Non ho lanciato commit_memoria_revisore.sh: con il merge in corso, un `commit -o` lo concluderebbe o fallirebbe. La riga va committata con il merge o subito dopo.

## VERDETTO: APPROVATO CON RISERVE

Review #923-MV. Diff staged su claude/mani-voce-firma (PR #435): solo `tests/test_unit_kernel.py`, +23/−4. Ho letto CLAUDE.md, lo stato del progetto e la memoria del revisore.

**Elementi esaminati**
- `tests/test_unit_kernel.py:11870`: il GitHub finto ora restituisce `title` e `body` del corpo ricevuto e risponde 201 al POST su `/comments`. Rischio: che il test nasconda un problema del codice. Esito: ok. `_firma_richiesta` (modules/sviluppo/richieste.py:128) firma proprio con `info["title"]`/`info["body"]` e senza di essi restituisce False. Il finto quindi fa quello che fa GitHub e non toglie nessun controllo. Il caso senza firma resta coperto altrove: `tests/test_unit_cassetta.py:1536` vuole «Successo parziale» e «NON firmata».
- `tests/test_unit_kernel.py:11904`: T100a ora vuole le chiamate GET, POST, POST, con la terza su `/issues/42/comments`. Rischio: un'asserzione più debole. Esito: ok, anzi è più forte di prima. Prova che il commento firmato parte davvero nel giro completo del kernel. Non verifica che la firma nel commento sia valida, ma quello è compito dei test della firma.
- `tests/test_unit_kernel.py:11885-11894`: crea la chiave di prova con `genera_chiavi` in `tempfile.mkdtemp()` e punta `CHIAVE_PUBBLICA` alla sua pubblica. Rischio: che una chiave finisca nel repo. Esito: ok. La cartella è fuori dal repo, `genera_chiavi` rifiuta comunque i percorsi dentro il repo (modules/sviluppo/firma.py:128) e `git status --untracked-files=all` non mostra file nuovi.
- `tests/test_unit_kernel.py:11946-11953`: il finally rimette `_http`, `CHIAVE_PUBBLICA` e le tre variabili d'ambiente, compreso `GAS_FIRMA_CHIAVE`. Rischio: che la chiave di prova si veda nei blocchi dopo T100, visto che il runner è un solo processo. Esito: ok quando il blocco arriva al try interno. Dopo T100 nel file non ci sono altri usi di `GAS_FIRMA_CHIAVE` o `CHIAVE_PUBBLICA`. `firma.py` non tiene copie in memoria: `_percorso_privata` rilegge la variabile d'ambiente a ogni chiamata.

**Verifica eseguita**: ho rilanciato `python tests/test_unit_kernel.py` e ottengo `=== RIEPILOGO: 1225 PASS, 0 FAIL ===`, lo stesso numero dichiarato.

**Riserve (bassa)**
1. bassa: la preparazione nuova (`genera_chiavi` + assert, import di `cryptography`, scrittura di `k.pub`, righe 11885-11894) sta fuori dal try interno ma viene dopo `_r100._http = _http100` e dopo il cambio delle variabili d'ambiente. Se fallisse, per esempio con `cryptography` assente, il try esterno segnerebbe il FAIL ma `_http` e `GAS_FIRMA_CHIAVE` resterebbero cambiati per i blocchi successivi. Lo schema esisteva già per `_http`; questa fetta aggiunge altri punti in cui può fallire. Correzione: spostare la preparazione dentro il try/finally, oppure mettere il patch subito prima del try. `cryptography` è in requirements.txt, quindi in CI il rischio è basso.
2. bassa: la cartella temporanea con la chiave privata di prova (`_dir100`) non viene rimossa: manca `shutil.rmtree` nel finally. È una chiave usa e getta in /tmp con permessi 600, non va nel repo e non è quella vera.

**Rischio escluso**: non ho verificato il comportamento sul Mac con la chiave vera, né che l'esecutore accetti la firma prodotta nel giro del kernel. Qui non si riproduce, e il test usa di proposito solo una chiave di prova.

**Memoria**: aggiunta la riga #923-MV e una lezione: quando cambia il testo che un tool restituisce, va lanciato anche il runner del kernel. Commit 222bc961 fatto con `scripts/commit_memoria_revisore.sh`.

File: /home/user/Gas/tests/test_unit_kernel.py, /home/user/Gas/.claude/agents/memoria_revisore.md

## VERDETTO: BOCCIATO

Review #924-MV della PR #435, ramo claude/mani-voce-firma. Il diff staged è di 7 file (+343/−38) e chiude N-1…N-4 della 2ª revisione di sicurezza (commento 7397528498).

**Motivo del blocco: N-1 si aggira ancora.** L'ho provato con chiavi Ed25519 vere, generate dalla fixture `env`, e con il GitHub finto `HttpCommenti`. Lo script è in /tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/test_bypass_924.py.

Due sequenze passano:
- **ESITO «ferma» in mezzo.** Sequenza: ESITO 1 «pronta» PR 412 sha fff…, poi ESITO 2 «ferma» PR 412, poi ESITO 3 «pronta» PR 412 sha bbb… A quel punto «mergia 412» senza SHA viene firmato su bbbbbbb (il test fallisce sull'assert: il COMANDO è scritto).
- **ESITO «pronta» per un'altra PR in mezzo.** Sequenza: ESITO 1 «pronta» PR 412, poi ESITO 2 «pronta» PR 999, poi ESITO 3 «pronta» PR 412 sha bbb… Anche qui «mergia 412» viene firmato su bbbbbbb.

Chi può farlo è lo stesso attaccante dell'N-1 originale, cioè chi scrive gli ESITO. Oggi c'è un'attenuante: gli avvisi ora mostrano versioni diverse. Ma il controllo nel codice «dopo un secondo avviso per la stessa PR serve mergia N <sha7>», dichiarato chiuso nel piano §7, si aggira.

### Citazioni
- `modules/sviluppo/cassetta.py:519`: `_versione_nuova` restituisce False se `voce.get("pr") != pr`. La voce precedente però può essere una lapide (`pr: None`, scritta a `modules/sviluppo/cassetta.py:424` per ogni ESITO non vecchio, anche «ferma») oppure la domanda di un'altra PR. Così «cambiata» si azzera e l'informazione «c'era un avviso vivo senza risposta per la 412» va persa. **Blocco (R-924MV-1, gravità media).** Correzione proposta: la lapide e la domanda nuova devono portarsi dietro un segno del tipo «c'era un avviso di merge vivo e senza risposta», da qualunque voce precedente (lapide, altra PR, stessa PR). `_versione_nuova` deve dare True se quel segno c'è, a prescindere dalla PR della voce precedente. Servono i due test di regressione dello scratchpad.
- `modules/sviluppo/cassetta.py:953`, prefisso SHA scritto. Lo SHA scritto viene confrontato con `sha.startswith` sullo SHA unico della domanda: nessuna ambiguità possibile. La regex accetta le maiuscole, normalizzate con `lower()` in `modules/sviluppo/esiti.py:336`. **ok.** Però il controllo vale anche per un NO: «no 412 abcdef1» con lo SHA sbagliato viene rifiutato (provato). Lo stesso succede a un NO dato a voce se nel frattempo è arrivato un ESITO nuovo (`modules/sviluppo/cassetta.py:957`, provato: «è cambiata dopo la mia domanda», 0 scritti). Questo contraddice «il NO vince». **Riserva (R-924MV-2, gravità bassa):** applicare i due controlli solo a MERGIA.
- `modules/sviluppo/cassetta.py:886`, N-4. Con `per_no` contano come risposta solo i NO. Provato: MERGIA poi NO si scrive; un secondo MERGIA dà «già risposto»; un secondo NO dà «già risposto». Un MERGIA dopo un NO resta rifiutato, perché la risposta conta per tutte le azioni. **ok.**
- `modules/sviluppo/cassetta.py:531`, N-3 (`_richiesta_firmata`). Passa i login "gas"/"gas", quindi conta solo la firma. Legge al massimo 3 pagine: oltre i 300 commenti il risultato è False, cioè chiuso nel dubbio. Un errore HTTP dà None e il ciclo si ferma per riprovare. Senza chiave pubblica: False, quindi niente domande (voluto). **ok.** Nota cosmetica: senza chiave l'avviso dice «non porta la firma di Gas (non l'ho scritta io)», che è fuorviante.
- `modules/sviluppo/esecutore.py:510`: `comando_merge` ora rifà `richiesta_firmata` prima di `decidi_merge`. È il controllo vero nel codice per N-3, e copre anche una issue modificata dopo la firma. **ok.**
- `modules/sviluppo/esecutore.py:457`: `comando_verifica` controlla solo titolo e corpo. Non può vedere i commenti iniettati (il caso di prova di N-2): contro quelli resta solo la regola del prompt in `.claude/esecutore_richieste.md:56`. Né `verifica` né `scegli` sono vincolanti per la sessione, perché è lei a lanciarli; il controllo che non si può aggirare è quello in `comando_merge`. Inoltre `verifica` non controlla «aperta / da-gas / non annullata». **ok, con il limite dichiarato** (stessa fiducia del prompt).

### Altri casi provati
- Due ESITO con lo stesso SHA e id diversi: il MERGIA viene firmato su esito 2 con lo stesso SHA. È lo stesso commit, quindi **ok.**
- Domanda già risposta con NO, poi un ESITO nuovo: «mergia 412» viene firmato sulla versione nuova. È corretto, perché l'unica domanda aperta è quella nuova. **ok.**
- Voce con un ESITO nuovo arrivato fra la domanda e il «sì»: rifiutato. **ok.**

### Test
cassetta, esecutore ed esiti: 398 passed. Il runner del kernel e `test_unit_voice_server` non li ho rilanciati.

### Rischi esclusi
- Non verificato il comportamento reale di GitHub: corpo della issue restituito identico, cancellazione o modifica di commenti altrui, ordine di `since`. Solo GitHub finto.
- Non verificato il Mac reale con CONFERME di processi diversi.
- Non riletto `modules/telegram/bot.py`: non è nel diff. Il nuovo limite di 90 caratteri passa dallo stesso `comando_operatore`.

### Memoria
Riga #924-MV e una lezione aggiunte in /home/user/Gas/.claude/agents/memoria_revisore.md, committate in f6451965. L'indice staged non è stato toccato.

## VERDETTO: APPROVATO CON RISERVE

Secondo giro della review #925-MV sul diff staged di claude/mani-voce-firma (PR #435). Prima della review ho letto CLAUDE.md (sezione 5 e sezione 8), lo stato del progetto (per R-924MV) e la mia memoria. Per le parti non toccate resta valida l'analisi di #924.

**Elementi del diff esaminati**
- `modules/sviluppo/cassetta.py:518`: `_avviso_vivo` porta avanti il segno «avviso vivo» quando la voce precedente ha una PR oppure `cambiata`, finché `_comandi` non registra una risposta con la stessa coppia (richiesta, quando). Se `_comandi` non si legge o va in eccezione, dà True. Rischio esaminato: un nuovo modo di azzerare il segno. Esito: **ok** per le sequenze richieste. Ho rifatto le prove nello scratchpad con chiavi di prova:
  - ESITO «ferma» in mezzo: chiuso.
  - ESITO per un'altra PR in mezzo: chiuso.
  - Invio fallito con le domande ripristinate a `domande_prima`, poi un nuovo tentativo e una versione nuova: «mergia 412» viene rifiutato con «più versioni».
  - «no 412», poi due versioni nuove: la seconda chiede lo SHA.

  Una lapide con `cambiata` non può mai avere risposta, perché `richiesta_della_pr` vuole una PR intera. Quindi il segno sopravvive finché non c'è una domanda con PR e l'operatore le risponde. Questo crea più attrito ma va nel verso sicuro (fail-closed).
- `modules/sviluppo/cassetta.py:432`: la lapide e la domanda nuova ora prendono `cambiata = gia_vivo`. Rischio esaminato: una potatura in `_domande_potate` che fa perdere il segno. Esito: **ok**. Una domanda viva non viene mai potata. Una lapide viene potata solo oltre 1000 voci e per data, cioè su domande già scadute (7 giorni).
- `modules/sviluppo/cassetta.py:413`: ramo `vecchio`, cioè un ESITO con data precedente alla domanda in memoria, che non scrive la domanda. Rischio esaminato: un ESITO vecchio recuperato. Esito: **riserva R-925MV-1, gravità media, non bloccante**. Il test `test_esito_vecchio_recuperato` nello scratchpad FALLISCE. Sequenza:
  1. Arriva prima l'ESITO bbbb (15:30) e Gas manda l'avviso.
  2. Poi viene recuperato l'ESITO aaaa (15:20).
  3. Gas manda comunque, alla riga `modules/sviluppo/cassetta.py:451`, l'avviso «PR #412 (versione aaaaaaa) … Vuoi che la mergi? Rispondi «mergia 412»», ma non segna `cambiata` sulla domanda viva.
  4. «mergia 412» firma il comando sulla versione bbbb, mentre l'ultimo avviso letto dall'operatore era aaaa.

  È lo stesso danno di N-1. La condizione però è anomala: l'ESITO più nuovo deve essere elaborato prima del vecchio, cosa che succede solo con autori diversi tra sospesi e ammessi o con un commento vecchio modificato fuori da `visti`. Per questo non la considero bloccante. Correzione consigliata in questa PR (poche righe): nel ramo `vecchio`, se l'esito propone il merge e la voce attuale è una domanda viva con SHA diverso, mettere `cambiata=True` su quella voce. In alternativa, mandare l'avviso vecchio senza la domanda di merge («superato da un esito più recente»). Va aggiunto un test con la sequenza nuovo → vecchio.
- `modules/sviluppo/cassetta.py:963` e `modules/sviluppo/cassetta.py:971`: i controlli sullo SHA scritto, su `atteso` e su `cambiata` valgono solo per MERGIA. Rischio esaminato: un NO rifiutato. Esito: **ok**, R-924MV-2 chiusa. «no 412 abcdef1» e il NO a voce dopo un cambio vengono scritti.
- `modules/sviluppo/cassetta.py:1048`: a voce, `merge_a_voce` salva come atteso (sha, esito_id), mentre il terzo controllo (`atteso is None`) viene saltato. Rischio esaminato: con `cambiata` vera, la voce aggira la richiesta dello SHA. Esito: **riserva R-925MV-2, gravità bassa**. Il «sì» basta: la domanda di conferma nomina la versione («versione bbbbbbb») ma non avverte che sono arrivate più versioni. A voce l'operatore difficilmente confronta uno SHA a orecchio. Consiglio: con `cambiata` aggiungere alla domanda di conferma «attenzione: sono arrivate più versioni, l'ultima è …».
- `modules/sviluppo/esiti.py:277`: testo cosmetico dell'avviso senza firma. Esito: **ok**.

**Flusso normale**: con un solo avviso, «mergia 412» senza SHA scrive il comando (prova `test_flusso_normale`: «Fatto … versione fffffff»). **ok.**

**Esecuzione**: le suite di cassetta, esecutore ed esiti danno **402 passed**, non 401 come indicato. La differenza è di un test: non la considero un problema, ma va riallineato il numero nei report. Siccome i testi di ritorno sono cambiati, ho rilanciato anche `tests/test_unit_kernel.py`: **1225 PASS, 0 FAIL**.

**Rischi esplicitamente esclusi**
- Comportamento reale su GitHub e Telegram (riordino reale dei commenti, `updated_at` di un ESITO modificato) non verificato: non riproducibile qui. Il caso R-925MV-1 l'ho provato solo con lo stub `HttpCommenti`.
- La parte N-2 e N-3 dell'esecutore (`comando_verifica`, `richiesta_firmata` in `comando_merge`) e il prompt `.claude/esecutore_richieste.md` non sono stati riesaminati in questo giro: vale l'analisi #924.

**Riserve da tracciare in `reports/stato_progetto.md`**
- R-925MV-1 (gravità media, non bloccante): un ESITO vecchio recuperato dopo uno nuovo manda la domanda di merge sulla versione vecchia senza segnare `cambiata`. Consigliato chiuderla prima del merge.
- R-925MV-2 (gravità bassa): a voce, con `cambiata`, il «sì» basta e la domanda di conferma non avverte che ci sono più versioni.

Memoria aggiornata (riga #925-MV più una lezione) e committata con `scripts/commit_memoria_revisore.sh` (commit 1b0ae4fa).

File:
- /home/user/Gas/modules/sviluppo/cassetta.py
- /home/user/Gas/.claude/agents/memoria_revisore.md
- Prove: /tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/test_bypass_925.py (per lanciarle va copiato in tests/; `test_esito_vecchio_recuperato` mostra l'aggiramento R-925MV-1)

## VERDETTO: APPROVATO CON RISERVE

Review #926-MV, terzo giro sul diff staged di claude/mani-voce-firma (PR #435). Prima della review ho letto CLAUDE.md (sezione 5), le righe della #435 in reports/stato_progetto.md e la memoria. Il verdetto #925-MV resta valido per il resto. Le due riserve sono chiuse. Il ramo `vecchio` non apre nuovi percorsi senza conferma. Resta una riserva bassa, R-926MV-1, che non blocca il commit.

**Elementi del diff esaminati**
- `modules/sviluppo/cassetta.py:436` — nel ramo `vecchio`, con un esito che propone il merge e una voce in memoria, la voce diventa `dict(voce, cambiata=True)`. Rischi esaminati: la copia potrebbe sporcare `domande_prima`; ESITO vecchio di un'altra PR; voce che è solo una lapide. Esito: ok.
  - È una copia nuova: con un invio fallito la voce torna identica, e al giro dopo prende `cambiata=True` (provato).
  - ESITO vecchio della PR 999 sopra la domanda della 412: la voce resta pr=412 con lo SHA bbbb. «mergia 999» e «mergia 999 aaaaaaa» non scrivono niente. «mergia 412» chiede lo SHA. Il caso diventa solo più restrittivo.
  - Lapide «ferma» seguita da un ESITO vecchio: la lapide prende `cambiata=True` e il segno passa all'ESITO nuovo tramite `_avviso_vivo`, quindi serve lo SHA. Si azzera solo dopo una risposta: corretto.
- `modules/sviluppo/cassetta.py:524` (`_avviso_vivo`) — la risposta si cerca con la coppia (numero, `quando` della voce), e `cambiata` non cambia `quando`. Rischio esaminato: un `cambiata` che resta per sempre. Esito: **riserva**, vedi R-926MV-1.
- `modules/sviluppo/cassetta.py:1057` — a voce, con `cambiata` e MERGIA, la domanda di conferma aggiunge «(attenzione: … più versioni …)». Vale solo per MERGIA; il NO resta senza attrito (R-924MV-2). Esito: ok.
- `tests/test_unit_cassetta.py:1720` — sequenza nuovo, poi vecchio. Controlla che l'avviso vecchio sia partito, che «mergia 412» venga rifiutato senza scrivere niente e che «mergia 412 bbbbbbb» funzioni. Esito: ok. Anche `tests/test_unit_cassetta.py:1732` è ok.
- Lo script test_bypass_925.py ora è verde, compreso `test_esito_vecchio_recuperato` (prima mostrava l'aggiramento). Il suo pytest conta 189 passed perché importa con `*` anche tutti i test della cassetta.

**Test rilanciati**
- Cassetta, esecutore ed esiti: 404 passed.
- Runner del kernel (`tests/test_unit_kernel.py`): 1225 PASS, 0 FAIL.
- Script nuovo: /tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/test_probe_926.py, 4 casi, tutti come descritto sopra.
- Nel diff nessuno slicing della cronologia dei messaggi. I tagli `[-LETTURE_MAX:]` e `[-VISTI_MAX:]` riguardano liste dello stato della cassetta, non la storia della chat.
- Le eccezioni restano nell'`except` §9 di `controlla_esiti`.

**R-926MV-1 (gravità bassa)** — ESITO vecchio recuperato DOPO che la domanda ha già avuto risposta. Sequenza provata in test_probe_926.py::test_vecchio_dopo_risposta:
1. Arriva l'avviso b e l'operatore risponde «mergia 412».
2. Viene recuperato un ESITO vecchio (aaaa). Parte un avviso con «Vuoi che la mergi?», ma ogni risposta viene rifiutata con «non ti ho chiesto / già risposto».
3. La voce già risposta prende `cambiata=True`, ma `_avviso_vivo` trova prima la risposta e restituisce False.
4. Arriva un ESITO nuovo (cccc): la domanda nasce con `cambiata=False` e «mergia 412» senza SHA firma la versione cccc.

L'avviso aaaa era una domanda viva senza risposta, quindi è lo stesso schema della N-1. Servono però due anomalie insieme (recupero tardivo dopo la risposta e poi una versione nuova), e il primo MERGIA era già stato dato dall'operatore: per questo è bassa.

Correzioni possibili:
- nel ramo `vecchio`, con una voce già risposta, non chiedere «Vuoi che la mergi?» (`domanda=False`);
- oppure registrare l'avviso vecchio come avviso vivo da considerare nell'ESITO successivo.

**Rischi esclusi (non verificati)**
- Comportamento con il vero canale Telegram, il server voce e l'esecutore cloud attivo: non riproducibile qui, ho usato i doppi di test.
- La frequenza reale di un ESITO vecchio recuperato dopo uno nuovo, che dipende dall'ordinamento e dalla paginazione dell'API di GitHub: non riproducibile in dev.
- Non ho rieseguito la suite completa fuori da cassetta, esecutore, esiti e kernel.

**Memoria**
- Riga #926-MV e una lezione aggiunte in /home/user/Gas/.claude/agents/memoria_revisore.md.
- Committata con `scripts/commit_memoria_revisore.sh` (commit ecd5c3b8).

## VERDETTO: APPROVATO CON RISERVE

Review #927-MV, quarto giro sul diff staged di claude/mani-voce-firma (PR #435). Ho letto CLAUDE.md (sez. 5), stato_progetto.md (riga della firma Ed25519) e la memoria del revisore.

**Cosa ho controllato nel diff**
- `modules/sviluppo/esiti.py:277`: con `superato=True` un ESITO che propone il merge chiude con «Niente domanda di merge: … esito più recente.» e non arriva mai a «Vuoi che la mergi?». Questo controllo viene prima di `domanda=False` (N-3). Per un esito che non propone il merge il testo resta identico: l'ho provato (`frase_esito` di un esito «fallita» con e senza `superato`). Esito: ok.
- `modules/sviluppo/cassetta.py:457`: `controlla_esiti` passa `superato=vecchio` all'invio. Quando l'esito è vecchio la PR non viene mai ricordata, perché il blocco dopo l'invio richiede `not vecchio`. La marcatura `cambiata=True` di R-925MV-1 resta in `modules/sviluppo/cassetta.py:436`. Esito: ok.
- `tests/test_unit_cassetta.py:1739`: il test nuovo controlla il testo inviato (c'è «esito più recente», manca «Vuoi che la mergi»). Esito: ok.
- Le sonde. Il vecchio `test_probe_926.py::test_vecchio_dopo_risposta` guardava solo lo stato, quindi ne ho scritto uno nuovo che legge i testi inviati: `/tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/test_probe_927.py`, 4 passed. Risultati:
  - L'avviso vecchio (aaaaaaa) arrivato dopo la risposta non fa nessuna domanda.
  - Dopo la risposta «mergia 412», «mergia 412 aaaaaaa» e «mergia 412 bbbbbbb» non scrivono niente.
  - Un ESITO nuovo (ccccccc) fa la domanda su ccccccc, e «mergia 412» firma ccccccc. Ora è coerente: l'ultimo avviso con una domanda è proprio quello.
  - Caso vecchio senza risposta: l'avviso non fa domande, «mergia 412 aaaaaaa» viene rifiutato e «mergia 412 bbbbbbb» passa.
  - Quindi non resta nessuna domanda viva senza risposta che si possa confondere.
  - Nota: «no 412» dopo un MERGIA scrive comunque un NO. È voluto (N-4, un NO è solo più restrittivo), non è una regressione.
- Flusso normale: l'avviso chiude con «Rispondi «mergia 412» oppure «no 412».», `cambiata` vale False e «mergia 412» scrive un solo comando. Invariato.
- Test ufficiali: cassetta, esecutore ed esiti danno 405 passed (rilanciati da me). Nel diff non c'è nessun nuovo taglio della history con `[-N:]` e nessuna simulazione di tool. Le eccezioni restano intercettate (§9).

**Riserve**
- R-927MV-1, cosmetica: la frase a voce (`modules/sviluppo/cassetta.py:658`, `frase_voce`) non riceve né `superato` né `firmata`. Per un ESITO vecchio, e anche per uno senza firma valida (N-3), dice ancora «ti ho chiesto su Telegram se mergiarla», mentre su Telegram la domanda non c'è. Non è un rischio per il merge: un «mergia» detto dopo viene comunque rifiutato o firma la domanda viva giusta. È però una promessa falsa detta all'operatore.

**Cosa non ho verificato**
- I vocali Telegram reali e il server voce sul Mac: non si possono riprodurre qui.
- La suite completa del kernel: non l'ho rilanciata in questo giro, il diff tocca solo `modules/sviluppo` e i suoi test (nel giro #926 era 1225/0).
- Il prompt `.claude/esecutore_richieste.md` e `reports/mani_voce_piano.md`: invariati per R-926MV-1, valgono #924–#926-MV.

**Memoria**: aggiunta la riga #927-MV e una lezione in `/home/user/Gas/.claude/agents/memoria_revisore.md`, committate in c65e3d0e con `scripts/commit_memoria_revisore.sh`. Il diff staged non è stato toccato.

## VERDETTO: APPROVATO CON RISERVE

Review #928-MV: diff staged su claude/mani-voce-firma (PR #435), correzioni della 3ª revisione di sicurezza. Ho letto CLAUDE.md §5, lo stato del progetto, la mia memoria e il verdetto integrale della revisione (commento 7398663617). L'indice staged non è stato toccato: la sonda l'ho scritta in un file temporaneo fuori dall'indice e l'ho cancellata.

**Elementi del diff esaminati**
- `modules/sviluppo/cassetta.py:1024` — `_nuovo_codice` crea con `secrets` un codice di 5 caratteri (alfabeto di 24, circa 8 milioni di combinazioni), diverso dal codice della domanda precedente. Rischio esaminato: codice prevedibile o scelto da chi scrive gli ESITO. Il codice va solo nell'avviso Telegram e nel file di stato al livello 3. Non compare nella frase a voce, nel COMANDO firmato, nei messaggi di rifiuto né nel «Fatto». Esito: ok.
- `modules/sviluppo/cassetta.py:1118` — un MERGIA scritto vale solo se il codice è uguale a quello salvato nella domanda. Ho provato ad aggirarlo:
  - «mergia 412» senza codice: rifiutato.
  - codice di un avviso precedente: rifiutato con «non è quello».
  - le 7 cifre di SHA falsificate: rifiutate.
  - domanda senza codice, cioè di prima dell'aggiornamento: rifiutata.
  - codice in minuscolo: accettato, ed è corretto (viene messo in maiuscolo).
  Esito: ok.
- `modules/sviluppo/cassetta.py:1204` e `modules/sviluppo/cassetta.py:1197` — a voce, con la domanda cambiata, niente MERGIA. Sonda: `merge_a_voce` rifiuta subito, e anche una chiamata diretta a `rispondi_merge` con `atteso` corretto viene rifiutata con «per scritto»; nessun commento scritto. Con più richieste per la stessa PR il MERGIA a voce è ambiguo e viene rifiutato. Esito: ok.
- `modules/sviluppo/cassetta.py:994` e `modules/sviluppo/cassetta.py:1054` — `richieste_della_pr` restituisce tutte le richieste che hanno una domanda per quella PR. Per un NO ignora la scadenza (F4), quindi il NO va su tutte. Un MERGIA con più richieste viene rifiutato (F2). Esito: ok.
- `modules/sviluppo/cassetta.py:436` — niente domanda se un'altra richiesta ha già una domanda fresca per la stessa PR, anche se ha già avuto risposta: questo chiude l'attacco della revisione. Effetto collaterale: un ESITO falso messo prima su una richiesta vecchia toglie la domanda a quella legittima. Però non porta mai a un merge, e l'avviso spiega il motivo. Esito: ok.
- `modules/sviluppo/cassetta.py:581` — `_ricontrolla_no` riscrive un NO solo se la GET del commento risponde 404. Esito: **riserva R-928MV-1**, vedi sotto.
- `modules/sviluppo/firma.py:59` — `cryptography` ora si carica in cima al modulo, con `_CRYPTO_ERRORE` e `_crypto()`. Se la libreria manca, il modulo si carica lo stesso e ogni operazione con le chiavi è negata (§9 rispettato). Esito: ok.
- `tests/test_unit_esecutore.py:879` — il test sui nomi in radice confronta `sys.stdlib_module_names` più `cryptography` con i file e le cartelle nella radice del repo. Esito: ok.
- `modules/sviluppo/esecutore.py:476` — `verifica N` dice «non valida» per una richiesta chiusa, annullata, senza etichetta o che è una PR. Esito: ok.
- `modules/sviluppo/esiti.py:62` — la regex ora accetta 4-40 caratteri alfanumerici dopo il numero. Anche «no 412 XXXX» viene preso come NO, ed è innocuo. Esito: ok.

**Riserve**
- **R-928MV-1 BASSA (F3 chiusa a metà).** `_ricontrolla_no` guarda solo se il commento è stato cancellato (404). Chi ha il token può invece MODIFICARE il NO (PATCH) con un testo che non è più un NO. Sonda: GET con risposta 200 e corpo «ok, niente» → 0 riscritture e 0 avvisi. L'esecutore legge solo i NO nel formato esatto, quindi il MERGIA firmato prima torna valido: è lo stesso effetto di F3. Correzione: nella GET controllare che il corpo sia ancora un NO per quella PR (ad esempio con `esiti.contiene_no` / `leggi_comando` / `leggi_comando_firmato`), altrimenti riscriverlo e avvisare. Nel LIMITE del piano scrivere «cancellare o modificare».
- **Nota BASSA.** Vengono ricontrollati solo i 20 NO più recenti degli ultimi 8 giorni (`NO_CONTROLLATI_MAX`). Oltre quel numero gli altri non si guardano: oggi irrealistico, ma va dichiarato.
- **Nota BASSA.** Il «livello 3 nel cancello per i nomi in radice» suggerito per F5 non è stato fatto. Resta il test, che però fa da guardia solo dopo il merge, in CI.

**Rischi esplicitamente esclusi (non verificati)**
- Runner del kernel: non l'ho lanciato, è ancora in corso dalla tua parte.
- Comportamento reale su GitHub, ad esempio un 404 restituito per mancanza di permessi invece che per cancellazione: non riproducibile qui, ho usato solo il GitHub finto dei test.
- Collisione del codice con un avviso di due giri prima: è garantito solo che sia diverso da quello immediatamente precedente; probabilità circa 1 su 8 milioni, non provata.
- Lettura del codice da parte del modello attraverso la storia della chat Telegram: non verificata in questa review, mi sono fidato della 3ª revisione, punto (c).

**Test**: cassetta + esecutore + esiti 414 passed (rilanciati da me).

Memoria aggiornata con la riga #928-MV e la lezione «cancellare e modificare un commento di difesa sono lo stesso attacco». Ho lanciato lo script di commit della memoria, che ha toccato solo `/home/user/Gas/.claude/agents/memoria_revisore.md`.

File rilevanti:
- `/home/user/Gas/modules/sviluppo/cassetta.py`
- `/home/user/Gas/modules/sviluppo/firma.py`
- `/home/user/Gas/modules/sviluppo/esiti.py`
- `/home/user/Gas/modules/sviluppo/esecutore.py`
- `/home/user/Gas/reports/mani_voce_piano.md`
- `/home/user/Gas/.claude/agents/memoria_revisore.md`

## VERDETTO: APPROVATO

Review #929-MV, sul diff STAGED di claude/mani-voce-firma (PR #435). Ho letto CLAUDE.md, la mia memoria e le voci di stato_progetto su R-928MV. Il verdetto #928-MV resta valido. Questo giro chiude R-928MV-1, cioè il caso di un «no» già scritto che qualcuno modifica invece di cancellarlo.

Elementi del diff esaminati:
- `modules/sviluppo/cassetta.py:586` — Se la lettura del commento risponde 200, il «no» si lascia com'è solo se il commento è ancora un «NO #pr» per quella PR. Se risponde 404, oppure 200 con un testo diverso, Gas lo riscrive. Con altri codici riprova al giro dopo. Rischio esaminato: un commento modificato non riconosciuto, oppure riscritture inutili sugli errori temporanei. Esito: ok. Il commento riscritto si ricontrolla sotto il suo nuovo id, salvato in `no_riscritti`. Anche il caso «200 ma la risposta non è un dizionario» porta alla riscrittura, che è la scelta prudente.
- `modules/sviluppo/cassetta.py:615` — `_e_il_no` dice se un commento è ancora il «no» di quella PR, sui due tipi di comando (v1 e v2 firmato). Usa `esiti._righe` e cerca la riga esatta «NO #{pr}» fra le righe ripulite. Rischio esaminato: che sia più larga del controllo dell'esecutore. Se lo fosse, Gas terrebbe per buono un «no» che l'esecutore ignora. Esito: ok. Il controllo di `modules/sviluppo/esiti.py:398` (`contiene_no`, quello che blocca nell'esecutore a `modules/sviluppo/esecutore.py:307`) cerca una riga che sia esattamente «NO #N». Quindi ogni testo che `_e_il_no` accetta blocca anche l'esecutore. `_e_il_no` in più guarda il numero della PR, quindi è più stretta. Errori interni: restituisce False e Gas riscrive il «no».
- `tests/test_unit_cassetta.py:902` — Il finto `HttpCommenti` ora restituisce, quando Gas lo rilegge, il commento che ha scritto, oppure quello impostato in `risposte_get`. Rischio esaminato: che il test faccia passare tutto. Esito: ok. Nella seconda parte del test F3 (`tests/test_unit_cassetta.py:1813`) il commento riscritto viene riletto davvero col 200 e `_e_il_no` deve dire sì, altrimenti partirebbe un secondo avviso. I test nuovi a `tests/test_unit_cassetta.py:1852` e `tests/test_unit_cassetta.py:1863` coprono la modifica e i casi negativi: PR diversa, MERGIA, testo libero, None.
- `reports/mani_voce_piano.md:194` — Il LIMITE ora dice «cancellare o modificare», «al massimo i 20 più recenti» e «non è più un NO per quella PR». Sono coerenti con `NO_CONTROLLATI_MAX = 20` e col codice.

Verifica eseguita: cassetta + esecutore + esiti danno 416 passed, rilanciati da me.

Nota cosmetica, non bloccante: la docstring di `_ricontrolla_no` dice ancora «se uno manca lo riscrive», mentre ora vale anche per un «no» modificato.

Cosa NON ho verificato:
- Non ho rilanciato il runner completo del kernel (1225 PASS dichiarati, ma prima di questa correzione). La modifica non tocca il kernel.
- Non ho verificato contro le API vere di GitHub che un commento cancellato dia sempre 404 e mai, per esempio, 410. Con un 410 Gas riproverebbe a ogni giro senza mai riscrivere né avvisare. Dalla sandbox non si può riprodurre.
- La finestra tra la modifica del «no» e il ricontrollo resta aperta per costruzione (un giro della cassetta). È dichiarata nel LIMITE.

Riga contatore #929-MV aggiunta a `/home/user/Gas/.claude/agents/memoria_revisore.md` e committata con lo script (commit 6920fe03). Non ho toccato l'indice staged.

## VERDETTO: APPROVATO CON RISERVE

Review #930-MV. Ho esaminato il diff staged su claude/mani-voce-firma (PR #435) con le correzioni G1–G4 della 4ª revisione di sicurezza (commento 7399639339: l'id 7399638339 restituisce 404). Prima della review ho letto CLAUDE.md, stato_progetto.md e la mia memoria. L'indice staged non l'ho toccato: le sonde le ho fatte con un file temporaneo, poi cancellato. Le suite cassetta, gate, esecutore ed esiti danno 1273 passed.

**Elementi del diff esaminati**
- `modules/sviluppo/cassetta.py:1208`: `bersagli_no` prende come bersagli le domande dello stato per la PR e i comandi del registro per la PR degli ultimi 8 giorni (FIRMA_GIORNI + 1), senza controllare lo stato della issue. Ho rifatto le 4 prove G1 sul codice, insieme alla logica dell'esecutore, per cui un NO dopo l'ultimo ESITO blocca:
  - (1) issue chiusa e poi riaperta: il MERGIA sta nel registro, quindi il NO si scrive anche sulla issue chiusa.
  - (2) ESITO «tappo»: il NO si scrive dal registro. Se il tappo viene tolto, il NO resta dopo l'ESITO originale e blocca. Se invece si aggiunge un ESITO nuovo dopo il NO, il MERGIA non risponde più all'ultimo ESITO (V-5).
  - (3) tappo con una richiesta vecchia: vengono prese sia la #1 (dalla domanda) sia la #2 (dal registro).
  - (4) annullo: vedi la voce successiva.
  - Esito: ok.
- `modules/sviluppo/cassetta.py:201`: `_no_per_annullo` scrive i NO sulla richiesta per ogni PR con un MERGIA registrato. `annulla` lo chiama anche quando la issue è già chiusa, e `annulla_a_voce` chiede conferma anche in quel caso. Rischio esaminato: un annullo seguito da una riapertura. Esito: ok. I NO non scritti vengono segnalati con «ATTENZIONE».
- `modules/sviluppo/cassetta.py:491`: allarme quando le prime 7 cifre sono uguali ma lo SHA intero no; in quel caso niente domanda. Le versioni vengono salvate nello stato prima dell'invio e ripristinate da `prima` se l'invio fallisce. Esito: ok.
- `modules/sviluppo/cassetta.py:1321` e `modules/sviluppo/cassetta.py:1338`:
  - A voce il MERGIA viene rifiutato quando nello stesso periodo c'è stato un altro SHA, anche se quella domanda aveva già avuto risposta. Nel dubbio rifiuta (fail-closed).
  - Il codice di un avviso vecchio riceve il diniego «la PR è cambiata dopo».
  - `_nuovo_codice` non riusa mai i codici di prima.
  - Esito: ok.
- `modules/sviluppo/esiti.py:219`: `SHA_CIFRE = 16`, cioè 64 bit da falsificare: non si fa in tempi pratici. Esito: ok.
- `modules/gate/gate.py:537`: `_ombreggia_o_firma` mette al livello 3 (mai scritto, nemmeno con la firma) tutto `modules/sviluppo/` (maiuscole comprese) e i nomi in radice della libreria standard, di cryptography, sitecustomize e usercustomize, anche in versione .pyc, .so, .pyd e .pth. Ho controllato che nessuna cartella di oggi in radice venga bloccata (brains, clients, knowledge, modules, reports, scripts, tests, tools) e che «code.md» resti al livello 1. Esito: ok.
- `modules/sviluppo/cassetta.py:658`: riserva R-930MV-1, descritta sotto.

**Riserve**
- **R-930MV-1 (BASSA, da chiudere prima di mettere la chiave pubblica):** il tetto di G3, «un tentativo all'ora», è legato all'id ORIGINALE del NO (`tentati[str(x["id"])]`) e non al commento che si sta controllando adesso.
  - Sonda `test_probe_930`: NO cancellato, Gas lo riscrive (nuovo id 99), l'attaccante cancella anche il NO riscritto. Ai minuti 5, 10, 30 e 55 non c'è nessuna riscrittura; arriva solo al minuto 61.
  - La finestra di F3 passa da un giro (5 minuti) a circa un'ora, contro la regola di M1 «un NO ferma sempre e comunque». Anche un errore temporaneo del POST ora fa aspettare un'ora.
  - Il ciclo era già risolto salvando lo stato prima del POST. Correzione: legare il tetto all'id `attuale`, oppure limitare solo l'avviso e non la riscrittura.
  - La frase del LIMITE in `reports/mani_voce_piano.md` («fra la cancellazione e il ricontrollo (un giro della cassetta)») ora non è più esatta.
  - L'ho tenuta BASSA perché un esecutore ingannato può già cancellare il NO e mergiare nello stesso istante (limite dichiarato).
- **R-930MV-2 (BASSA):** se la issue viene bloccata (lock), il POST del NO fallisce.
  - Gas lo dice onestamente («NON è scritto», «ATTENZIONE»), ma il NO non scritto non va nel registro e non viene ritentato da solo.
  - Il LIMITE non parla del blocco della issue: basta una riga.

**Rischi esplicitamente esclusi**
- Non ho verificato il comportamento reale di GitHub con issue chiuse o bloccate (permesso di commentare, codici HTTP): ho provato solo con il GitHub finto dei test, perché il repo reale delle richieste non è raggiungibile in dev.
- Non ho rifatto la collisione SHA reale.
- Non ho controllato il runner del kernel, che secondo l'agente è ancora in corso: va confermato prima del commit.

Memoria: riga #930-MV e una lezione nuova scritte in `/home/user/Gas/.claude/agents/memoria_revisore.md`, committate in 81754cc9. Sonda in `/tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/p/test_probe_930.py`.

## VERDETTO: APPROVATO

Review #931-MV, diff STAGED su `claude/mani-voce-firma` (PR #435). Ho controllato solo le modifiche di questo giro (R-930MV-1 e R-930MV-2). Per il resto del diff resta valido il verdetto #930-MV. Letture obbligatorie fatte: CLAUDE.md §5, reports/stato_progetto.md, memoria del revisore (ho applicato la lezione del #930: il limite di frequenza va legato all'oggetto attaccato).

**Punti del diff esaminati**
- `modules/sviluppo/cassetta.py:660` — ora il tetto dei tentativi si legge da `tentati[str(attuale)]`, cioè dall'id del commento controllato adesso, e vale solo per `RIPROVA_NO_MIN` minuti. Rischio esaminato: un NO riscritto e poi cancellato di nuovo lasciava la difesa ferma per un'ora (R-930MV-1). Il nuovo id non ha tentativi registrati, quindi si riscrive al giro dopo. Esito: ok.
- `modules/sviluppo/cassetta.py:611` — `RIPROVA_NO_MIN = 10`. Rischio esaminato: un ciclo di POST se lo stato non si salva. Il tentativo si salva prima del POST e, se il salvataggio fallisce, si esce con `return` senza scrivere niente. Al massimo c'è una riscrittura ogni 10 minuti per ogni commento fallito. La potatura di `no_tentati` a FIRMA_GIORNI+1 giorni resta. Caso limite: dopo un POST riuscito il salvataggio finale di `no_riscritti` fallisce. Allora dopo 10 minuti si scrive un NO doppio, che è innocuo perché un NO in più ferma e basta. Esito: ok.
- `modules/sviluppo/cassetta.py:614` — docstring aggiornata (salvataggio prima del POST, nuovo tetto). La nota cosmetica del #929 («se uno manca») ora dice «manca o è cambiato». Esito: ok.
- `tests/test_unit_cassetta.py:1977` — test rinominato: niente nuova scrittura in tre giri allo stesso orario, nuova scrittura dopo 11 minuti. Esito: ok.
- `tests/test_unit_cassetta.py:1992` — nuovo test: il fake `HttpCommenti` dà id diversi ai commenti (campo `ids`, `tests/test_unit_cassetta.py:910`), il NO riscritto (id 99) viene cancellato e si riscrive al giro dopo senza far passare tempo. Prova esattamente R-930MV-1. Esito: ok.
- `reports/mani_voce_piano.md:194` — nel LIMITE del §7 c'è ora la frase sulla issue bloccata (lock: Gas lo dice ma non riprova, R-930MV-2) e la finestra corretta («un giro della cassetta, 10 minuti dopo una riscrittura fallita»). Esito: ok.

**Prove eseguite**
- `tests/test_unit_cassetta.py`, `tests/test_unit_esecutore.py`, `tests/test_unit_gate.py`: 1173 passed.
- Sonda temporanea `test_probe_931`, eseguita e poi spostata in /tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/test_probe_931.py (l'indice staged non è cambiato):
  - NO cancellato tre volte di fila a 5 minuti di distanza: riscritto a ogni giro (5 commenti scritti in tutto); al giro senza cancellazione nessuna riscrittura.
  - Riscrittura fallita: niente a 9 minuti, riscritto a 11, poi fermo.

**Antipattern**: nessuno slicing della history, nessuna simulazione dell'output dei tool. Il `try/except` §9 di `_ricontrolla_no` resta intatto.

**Nota (non è una riserva)**: se l'attacco si ripete, ogni riscrittura riuscita manda un avviso Telegram. È il comportamento voluto (l'attacco si vede), ma può fare rumore.

**Rischio escluso**: non ho verificato come si comporta l'API GitHub vera, cioè che un commento cancellato restituisca proprio 404 e che una issue bloccata rifiuti il POST con il codice previsto. Non si può riprodurre senza rete né credenziali; resta il limite già dichiarato nello stato del progetto. Non ho rilanciato il runner del kernel: lo stai rilanciando tu.

Memoria aggiornata con la riga #931-MV e committata (5b7602a5, solo /home/user/Gas/.claude/agents/memoria_revisore.md).

## VERDETTO: APPROVATO

Review #932-MV: diff STAGED su claude/mani-voce-firma (PR #435), correzione della verifica esterna V-1 BASSA sul filtro G4. Ho letto CLAUDE.md (sezione 5), stato_progetto.md (le parti su G4 e sulla firma) e la coda della mia memoria.

**Cosa ho controllato nel diff**
- `modules/gate/gate.py:549`: il livello 3 ora dipende solo dall'estensione dell'ultimo pezzo del percorso (`rpartition(".")[2]` dentro `_OMBRA_ESTENSIONI`), quando il primo pezzo ha un nome della libreria standard, di cryptography, sitecustomize o usercustomize.
  - Rischio esaminato: può un percorso caricabile da Python scendere sotto il livello 3? Ho provato i casi limite su `livello_scrittura`:
    - `JSON.PY` e `Json.Pyc` → 3: c'è `casefold`.
    - `json.py.` e `json.py ` → 3: `puliti` toglie punti e spazi finali.
    - `email/x.cpython-311-darwin.so` → 3; `email/sub/x.PY` → 3.
    - `cryptography/x.py` e `cryptography/hazmat/b.py` → 3.
    - `./json.py` e `email//x.py` → 3.
    - `sitecustomize.py` e `usercustomize.pth` → 3.
    - `json` senza estensione → 1, ed è corretto: non si importa.
    - `json.pyw` → 2: su Mac e Linux `.pyw` non è tra le estensioni che Python importa.
    - `__pycache__/json.cpython-311.pyc` → 2, ed è corretto: un .pyc dentro `__pycache__` si carica solo se accanto c'è il sorgente `json.py`, e quello resta al livello 3.
    - `email/.` → 1, ed è innocuo: è una scrittura su una cartella.
  - Il ragionamento sulle cartelle regge: una cartella senza `__init__.py` è solo un pezzo di namespace package. Il pacchetto vero (regolare) che si trova più avanti nel path prevale, e un `__init__.py` scritto dopo resta al livello 3.
  - Il ramo `except` dà ancora 3 (fail-closed) e `modules/sviluppo/` resta tutto al livello 3 (`modules/sviluppo/a.md` → 3).
  - Esito: ok.
- `modules/gate/gate.py:542`: la riga `base = ... partition(".")[0]` sostituisce il vecchio `primo`/`est`.
  - Rischio esaminato: un nome come `email.d/x.py` deve ancora dare 3. Lo dà (blocca un po' più del necessario, senza danni).
  - Esito: ok.
- `tests/test_unit_gate.py:914`: quattro casi nuovi a livello 1 (`email/bozza.md`, `html/index.html`, `encodings/x.txt`, `calendar.md`). I casi a livello 3 restano nel parametrize di `test_ombre_e_codice_della_firma_mai_scritti_g4` (`tests/test_unit_gate.py:901`).
  - Esito: ok. Lanciato `tests/test_unit_gate.py`: 850 passed.
- `reports/mani_voce_piano.md:194`: il LIMITE descrive G4 come è ora il codice. Elenca .py/.pyc/.so/.pyd/.pth e omette .pyo, che il codice blocca comunque: imprecisione cosmetica. Esito: ok.

**Rischi esclusi**
- Non ho verificato il comportamento reale di import su macOS (file system che non distingue maiuscole e minuscole) né su Windows (.pyw/.pyd): non si riproduce in dev. Il ragionamento si basa sulla semantica documentata di importlib.
- Non ho verificato le ombre FUORI dalla radice. Esempio: `scripts/json.py` è al livello 2 (serve la firma umana), ma entrerebbe in gioco come `sys.path[0]` per chi lancia `python scripts/x.py`. È preesistente, non è una regressione di questo diff, ed è già al livello 2; lo segnalo come nota, non come riserva.

**Memoria**: riga contatore #932-MV aggiunta e committata da sola con `scripts/commit_memoria_revisore.sh` (bd080cfd). Il primo tentativo, fatto con un unico comando shell, è stato negato dal classificatore dei permessi; ho riscritto la riga con lo strumento di modifica, senza aggirare il blocco. L'indice staged non è stato toccato: dopo il commit restano gli stessi 3 file. File: /home/user/Gas/.claude/agents/memoria_revisore.md

## VERDETTO: BOCCIATO

Review #933-MV. Ho esaminato il diff staged sul ramo `claude/mani-voce-no-ricontrollo`: 3 file, +208/−64. Prima della review ho letto CLAUDE.md (§5), `reports/stato_progetto.md` (riga #435), la memoria del revisore e il commento della 5ª revisione (7400445973). L'indice staged non è stato toccato. Ho committato solo la memoria del revisore (8aee6a68).

**Motivo bloccante, R-933MV-1 (MEDIA): la riparazione di H1 apre una regressione del NO.**
- Se dopo un NO arriva un MERGIA nuovo sulla stessa coppia (richiesta, PR), Gas smette di difendere quel NO.
- Il flusso normale è proprio questo: «no» alla versione 1, correzione, «mergia» alla versione 2 con un ESITO nuovo.
- Da lì, chi ha scrittura sul repo delle richieste (cioè l'esecutore ingannato):
  1. cancella l'ESITO B e il NO;
  2. riporta la PR allo SHA della versione 1 con un force-push.
- `decidi_merge` vede come ultimo ESITO di nuovo A. Il MERGIA A, rifiutato dall'operatore, torna valido. Il MERGIA B viene ignorato perché la sua firma è legata a B. Nessun NO, quindi merge.
- Il codice di prima riscriveva il NO e bloccava il merge.
- L'eccezione «ripensamento» non serve a nulla di innocuo: il NO vecchio si riscrive solo se qualcuno lo cancella, e senza cancellazione non c'è nessun blocco del MERGIA voluto. Se lo cancella un attaccante, il risultato è solo un blocco, cioè il lato sicuro.
- **Correzione:** in `coppie_da_difendere` difendere il NO più recente di ogni coppia che ha un MERGIA nel periodo, togliendo la condizione «l'ultimo comando è un NO». Va rovesciato il test `test_no_seguito_da_un_mergia_nuovo_non_si_difende_h1` e corretta la frase del piano («se dopo il NO non è arrivato un MERGIA nuovo»).
- Sonda: `/tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/p933/test_probe_933.py`, test `test_probe_ripensamento_no_non_difeso`. Con MERGIA, NO, MERGIA e il NO cancellato, in 3 giri: 0 riscritture e 0 avvisi.

**Elementi del diff esaminati:**
- `modules/sviluppo/cassetta.py:635` — filtro finale di `coppie_da_difendere` (coppia con MERGIA e ultimo comando NO con id). Rischio: perdita di difesa nel ripensamento. **Blocco** (R-933MV-1 sopra).
- `modules/sviluppo/cassetta.py:684` — giro sulle ultime COPPIE_MAX (50) coppie, con l'avviso «troppi» oltre il tetto. È una lista di coppie, non la cronologia dei messaggi, quindi nessuna violazione del §5. Sonda H1 con 25 coppie MERGIA+NO in più: il NO giusto viene riscritto e l'operatore avvisato. **Ok.**
- `modules/sviluppo/cassetta.py:700` e `:702` — tetto dei tentativi anche in `_MEMORIA_NO`, e riscrittura anche con lo stato non scrivibile (H3). Rischio: ciclo o spam. **Riserva R-933MV-2 (BASSA):**
  - `no_riscritti` non sta in memoria e lo stato si rilegge dal disco a ogni giro (`modules/sviluppo/cassetta.py:338`). Così, con lo stato non scrivibile, un NO cancellato una sola volta viene riscritto ogni 10 minuti per sempre, con un falso avviso «cancellato» ogni ora.
  - Sonda `test_probe_h3_spam`: 13 NO nuovi in circa 2 ore.
  - Il piano dice «al più un NO in più» solo dopo un riavvio, ed è inesatto.
  - Il test `tests/test_unit_cassetta.py:1969` fissa questo comportamento («dopo 10 minuti di nuovo»).
  - Correzione: tenere anche i riscritti in `_MEMORIA_NO`.
- `modules/sviluppo/cassetta.py:738` e `:773` — `_altre_versioni` con 30 giorni per l'allarme e la «VERSIONE NUOVA», 7 giorni (DOMANDA_GIORNI) per il «sì» a voce; 100 SHA per PR (H6). Il test dell'allarme dopo 8 giorni passa. **Ok.**
- H4, sonda `test_probe_h4_21no`: 20 NO in più sulla stessa coppia, tutti cancellati, danno 1 riscrittura e 1 avviso in un giro. **Ok.**

**Note cosmetiche:**
- Il paragrafo «LIMITE (F3)» del piano, a `reports/mani_voce_piano.md:194`, dice ancora «al massimo i 20 più recenti».
- Se il registro dei comandi è illeggibile, `_comandi(...) or []` lascia senza difesa in silenzio. Era così anche prima.
- Il registro tiene 200 righe (COMANDI_MAX). Era così anche prima.

**Esecuzioni:** `tests/test_unit_cassetta.py` + `tests/test_unit_esecutore.py`: 333 passed. Le sonde girano sullo stesso codice: 214 passed.

**Rischi esclusi:**
- Runner del kernel (`tests/test_unit_kernel.py`) non lanciato: lo sta facendo l'agente principale e il diff non cambia testi di ritorno dei tool.
- Lato esecutore verificato solo leggendo `modules/sviluppo/esecutore.py:260` (`decidi_merge`), senza un GitHub reale.
- Non provato il force-push allo SHA vecchio con i check verdi.
- Non provati H2 e H5, che restano dichiarati.

**Memoria:** riga #933-MV e una lezione nuova in `/home/user/Gas/.claude/agents/memoria_revisore.md`, committate in 8aee6a68.

## VERDETTO: APPROVATO CON RISERVE

Review #934-MV: diff staged sul ramo claude/mani-voce-no-ricontrollo, secondo giro dopo il #933-MV BOCCIATO. Ho letto CLAUDE.md (sezione 5), lo stato del progetto (in modo mirato) e la mia memoria.

Cosa ho controllato nel diff:
- `modules/sviluppo/cassetta.py:614` — `coppie_da_difendere` ora difende il NO più recente (con id) di ogni coppia (richiesta, PR) che ha un MERGIA negli ultimi 8 giorni. Non serve più che l'ultimo comando sia un NO. Rischio esaminato: l'attacco della R-933MV-1 (MERGIA A, poi NO, poi MERGIA B, poi il NO viene cancellato). Sonda `test_p934_ripensamento`, con id dei commenti tutti diversi: 1 riscrittura e 1 avviso. Il test `tests/test_unit_cassetta.py:2044` col vecchio codice sarebbe rosso, perché la funzione restituiva un elenco vuoto. Esito: **ok, R-933MV-1 chiusa.**
- `modules/sviluppo/cassetta.py:668` — `riscritti = {**mem_r, **riscritti}`: unisce i NO riscritti tenuti in memoria con quelli salvati nello stato, e in caso di doppione **vince lo stato**. Rischio esaminato: lo stato può restare indietro rispetto alla memoria.
  - Caso puro (stato mai scrivibile), sonda `test_p934_h3_spam`: 2 commenti scritti in 13 giri da 11 minuti. Va bene.
  - Caso misto, sonda `test_p934_misto`: lo stato si salva alla prima riscrittura (60→100), poi non si salva più, e il 100 viene cancellato **una volta sola**. Risultato: **12 NO riscritti in 2 ore**, uno a ogni giro. Il motivo: lo stato su disco dice ancora 60→100 e copre il valore nuovo in memoria (60→112), quindi Gas controlla sempre il 100, che non c'è più. Lo stesso succede dopo ogni riavvio di Gas.
  - Esito: **riserva BASSA R-934MV-1.** È dalla parte sicura (blocca il merge), ma fa rumore. La frase del piano «al più un NO in più per riavvio» (`reports/mani_voce_piano.md:194`) è falsa in questo caso. Correzione in una riga: `riscritti = {**riscritti, **mem_r}`. La memoria la scrive solo questo thread dopo lo stato, quindi è sempre la più nuova. Poi va aggiunto un test per il caso misto.
- `tests/test_unit_cassetta.py:1969` — il test H3 ora usa `h.ids` e controlla due cose: nessuna riscrittura dopo 11 minuti, e una riscrittura se il riscritto viene cancellato di nuovo. Il fixture `env` (`tests/test_unit_cassetta.py:28`) azzera `_MEMORIA_NO` a ogni test, quindi la memoria non passa da un test all'altro. Esito: ok, ma il test copre solo il caso puro (vedi R-934MV-1).
- `modules/sviluppo/cassetta.py:640` e l'avviso oltre il tetto: `elenco[-COPPIE_MAX:]` taglia una lista di coppie, non la cronologia dei messaggi. Non è l'antipattern della sezione 5. Ok.
- Nota cosmetica del piano (LIMITE F3): «al massimo i 20 più recenti» è stato sostituito da «per coppia richiesta-PR, fino a 50». Ok.

**Sonde p933 rilanciate.** Le sonde vecchie davano allarmi falsi: il finto GitHub restituiva sempre id 99, quindi anche il NO originale era 99 e ogni riscrittura risultava «cancellata». Così `h3_spam` dava 14 commenti scritti e `ripensamento` ne dava 2. Le ho rifatte con `h.ids` in `/tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/p933/test_probe_934.py`. Risultati:
- ripensamento: 1 commento scritto
- h3: 2 commenti scritti, 1 avviso «cancellato», 1 avviso «stato»
- misto: 14 commenti scritti (la riserva R-934MV-1)

Le sonde h1 (25 coppie) e h4 (21 NO) sono invariate e ok. Suite cassetta + esecutore + esiti: **434 passed**.

**Cosa NON ho verificato:**
- Il comportamento con GitHub vero (risposte 404 e 200 per i commenti cancellati o modificati) e con un vero disco pieno o permessi negati sul Mac. Ho provato solo con un finto GitHub e con `_scrivi_stato` forzato a «fallito»: in sviluppo non si riproduce.
- Non ho rilanciato `tests/test_unit_kernel.py`, perché il diff non cambia testi che il kernel si aspetta parola per parola.

**Riserva da tracciare:** R-934MV-1 BASSA (`modules/sviluppo/cassetta.py:668`), con la correzione e il piano come sopra.

Memoria: riga #934-MV e una lezione nuova scritte in `/home/user/Gas/.claude/agents/memoria_revisore.md`, committata come 030ece3d. L'indice staged non è stato toccato: restano in staging i 3 file sotto review.

## VERDETTO: APPROVATO

Review #935-MV, diff staged sul ramo claude/mani-voce-no-ricontrollo, terzo giro. L'indice staged non l'ho toccato: è sempre di 3 file, +239/-65.

**Cosa ho controllato nel diff**
- `modules/sviluppo/cassetta.py:669`: ora `riscritti = {**riscritti, **mem_r}`, quindi quando stato e memoria non coincidono vince la memoria. Il rischio era che uno stato su disco rimasto indietro facesse riscrivere di continuo un NO già riscritto (era R-934MV-1). Esito ok. La memoria la scrive solo questo thread, alla riga 719, nello stesso momento in cui aggiorna `riscritti`, quindi è sempre la versione più nuova. Il salvataggio finale (righe 732-735) scrive l'insieme unito e non perde niente.
- `modules/sviluppo/cassetta.py:703`: il limite dei tentativi controlla sia lo stato sia la memoria, per l'id del commento che si sta guardando in quel momento. Il rischio era che dopo un riavvio ci fossero riscritture ripetute. Esito ok: dopo un riavvio, nella sonda, c'è esattamente una riscrittura, poi si controlla il commento nuovo.
- `tests/test_unit_cassetta.py:2112`: il test nuovo copre il caso misto. Lo stato si salva alla prima riscrittura (60→100) e poi non più; il 100 viene cancellato una volta; in 12 giri c'è una sola riscrittura. Il rischio era che `_MEMORIA_NO` si portasse dati da un test all'altro. Esito ok: la fixture la azzera (`tests/test_unit_cassetta.py:28`).
- `reports/mani_voce_piano.md:194`: la frase «al più un NO in più per riavvio» è vera, verificata con la sonda qui sotto.

**Sonde**
- `test_probe_934` rilanciata, caso misto: 3 scritture in tutto (il «no 412», poi 60→100, poi 100→101) invece delle 12 e più del giro scorso. In memoria resta `{'60': 101}`, su disco `{'60': 100}`. Ripensamento: 1 riscrittura e 1 avviso. Stato mai scrivibile: 2 scritture. Totale 214 passed.
- `test_probe_935`, nuova: 4 riavvii simulati (memoria svuotata, stato fermo a `{60:100}`, il 100 resta cancellato), 12 giri per ogni riavvio. Le scritture cumulate sono 3, 4, 5, 6: esattamente un NO in più per riavvio, con 1 avviso «cancellato» per ciascuno.
- Suite: `tests/test_unit_cassetta.py` più `tests/test_unit_esiti.py` danno 312 passed; il test r934mv_1 passa.

Le sonde sono in `/tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/p933/test_probe_934.py` e `/tmp/claude-0/-home-user-Gas/bbb95bff-21f7-5fb1-9612-e74ec6e464ca/scratchpad/p933/test_probe_935.py`.

**Cosa non ho verificato**
- Il comportamento sul Mac reale, con un disco davvero pieno o permessi davvero negati: in dev si simula solo con il monkeypatch di `_scrivi_stato`.
- Le 2192 «suite collegate» che citi: non le ho rilanciate tutte, solo cassetta ed esiti. La parte del kernel non è toccata da questo giro.

**Nota cosmetica, non bloccante**: in `_MEMORIA_NO`, `tentati` e `riscritti` non vengono mai potati. Crescono senza limite finché il processo resta acceso, ma la crescita è trascurabile (pochi id al giorno).

Nessuna lezione nuova. La riga contatore #935-MV è aggiunta in `/home/user/Gas/.claude/agents/memoria_revisore.md` e committata con `scripts/commit_memoria_revisore.sh`, commit 20bf69db.

Verdetto originale #936-MV, testo integrale non ritoccato, messo in un blocco di codice perché il gate B lo rifiuta dopo il merge (cita file del CRM, che con la base 51c9828f non sono più nel diff di sessione):

```
## VERDETTO: APPROVATO CON RISERVE

Review #936-MV: merge staged di origin/main (51c9828f, #437 CRM a 12 caratteri) nel ramo claude/mani-voce-firma (HEAD 19abf235, base comune 078a32af). Ho letto CLAUDE.md, stato_progetto.md e la memoria del revisore.

**Cosa ho verificato**
- `modules/crm/server.py:66`: `TOKEN_MIN = 12`. Rischio: una versione sbagliata presa da un lato o una soglia diversa da quella decisa. Esito ok. I 7 file toccati solo da main (`__main__.py`, `scheda.py`, `server.py`, `installa.sh`, `tests/test_unit_crm.py`, `decisioni.md`, `guida.md`) sono nell'indice identici a 51c9828f, confrontati con `git diff --cached --quiet 51c9828f`.
- `modules/crm/scheda.py:43`: `PASSWORD_MIN = 12`. Rischio: si perde la #437. Esito ok. `tests/test_unit_crm.py` dà 226 passed. L'albero di lavoro è uguale all'indice.
- Il codice della #435 è intatto: i 21 file toccati solo dal ramo sono nell'indice identici a HEAD (0 differenze). Esito ok.
- `.claude/agents/memoria_revisore.md:2006`: righe di #921-CRM e lezione aggiunte dopo #935-MV. Rischio: una riga persa o duplicata nella risoluzione a mano. Esito ok. Ho confrontato le righe con `comm` sui due lati: 0 righe di HEAD mancanti, 0 righe di main mancanti, 0 righe inventate, 0 marcatori di conflitto.
- `reports/stato_progetto.md:12`: la riga della #437 viene da main, segnata MERGIATA, con i finding del bot. Esito ok. Anche la riga 10 (icona, #436 mergiata) e la riga 13 (Scheda clienti, «almeno 12 dalla decisione 23») sono corrette.
- `reports/stato_progetto.md:11`: è la riga «Notte 29→30 novembre». **Riserva R-936MV-1, BASSA.** Main su questa riga aveva cambiato «(almeno 16 caratteri, diverse» in «(almeno 12 caratteri dalla decisione 23, diverse». Nell'indice c'è la versione del ramo, uguale alla base: la modifica di main è persa e la riga dice ancora «almeno 16». Correzione: rimettere su quella riga la frase di main. È solo un documento, non blocca.

**Rischi esclusi**: non ho rilanciato la suite completa da 1410 test, solo quella del CRM, perché il codice del motore nell'indice è byte per byte uguale a uno dei due genitori, già revisionati come #921-CRM e #935-MV. Non ho verificato il contenuto di handoff, ultimo_report e diff_sessione: hai tenuto la versione del ramo e li riscrivi col fine-task.

Non ho toccato l'indice e non ho committato il merge.

**Riga contatore NON scritta da me.** Il comando che la aggiungeva e lanciava `scripts/commit_memoria_revisore.sh` è stato rifiutato dal controllo dei permessi (auto mode). Il file è nel merge in corso, quindi conviene che la aggiunga tu, a mano, in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md`, prima di committare il merge. Il testo da aggiungere:

```
#936-MV — 2026-12-06 — APPROVATO CON RISERVE — merge staged di origin/main 51c9828f (#437 CRM a 12) in claude/mani-voce-firma (19abf235): i 7 file solo-main nell'indice sono identici a main, i 21 solo-ramo identici a HEAD (codice #435 intatto), memoria_revisore.md unione esatta dei due lati (0 righe perse, 0 inventate, 0 marcatori); test_unit_crm 226 passed. R-936MV-1 BASSA: reports/stato_progetto.md:11 (Notte 29→30) ha ripreso la versione del ramo e ha perso la modifica di main «almeno 12 caratteri dalla decisione 23» (torna «almeno 16»): rimettere la riga di main.
- 2026-12-06 — In un merge con conflitti su righe lunghe, controllare riga per riga con comm le righe di OGNI lato assenti nel risultato: una modifica di un lato su una riga NON in conflitto vicina può sparire scegliendo «la versione del ramo» per il blocco.
```
```

Verdetto #936-MV RIEMESSO dal revisore per il gate B (stesso esito, citazioni di codice del diff di sessione; fine-task §«Gate B rosso su un verdetto»):

## VERDETTO: APPROVATO CON RISERVE

Review #936-MV (riemissione per il gate B, stessa sostanza). Oggetto: il merge di origin/main 51c9828f (#437, CRM a 12 caratteri) nel ramo claude/mani-voce-firma (HEAD 19abf235, base comune 078a32af), oggi committato come 92e48e40. Ho letto CLAUDE.md, stato_progetto.md e la memoria del revisore.

**Cosa ho verificato**
- `modules/sviluppo/firma.py:270` — `verifica(...)`, il controllo della firma Ed25519 dei COMANDO MERGIA. Rischio: nella risoluzione dei conflitti il codice della #435 prende la versione di main, che è più vecchia e non ha la firma. Esito ok: il file a HEAD è identico a 19abf235 (0 differenze).
- `modules/sviluppo/esecutore.py:137` — `richiesta_firmata(...)`, la RICHIESTA firmata dal Mac (V-2 della #435). Rischio: si perde il controllo che lega la richiesta a repo, issue, titolo e corpo. Esito ok: il file è identico a 19abf235.
- `modules/sviluppo/cassetta.py:244` — `_scrivi_stato(...)`, la scrittura atomica dello stato della cassetta (H1…H6). Rischio: una regressione dei giri #930-#935. Esito ok: il file è identico a 19abf235. Lo stesso vale per tutti i 21 file toccati solo dal ramo.
- `modules/crm/server.py:66` (contesto) — `TOKEN_MIN = 12`. Rischio: una soglia presa dal lato sbagliato. Esito ok. I 7 file toccati solo da main sono identici a 51c9828f.
- `modules/crm/scheda.py:43` (contesto) — `PASSWORD_MIN = 12`. Esito ok. `tests/test_unit_crm.py`: 226 passed.
- `.claude/agents/memoria_revisore.md:2006` — l'unione dei due lati. Esito ok: confronto con `comm`, 0 righe perse, 0 inventate, 0 marcatori di conflitto.
- `reports/stato_progetto.md:11` — la riga «Notte 29→30 novembre». **Riserva R-936MV-1, BASSA.** La riga aveva preso la versione del ramo e perso la modifica di main «almeno 12 caratteri dalla decisione 23». Va rimessa la frase di main. È solo un documento, non blocca. È stata chiusa nel secondo giro (#937-MV).

**Rischi esclusi**: non ho rilanciato la suite completa, solo `test_unit_crm`, perché il codice del motore nel merge è uguale byte per byte a uno dei due genitori, già revisionati (#921-CRM e #935-MV). Non ho verificato handoff, ultimo_report e diff_sessione, che il fine-task riscrive.

Verdetto originale #937-MV, testo integrale non ritoccato, messo in un blocco di codice perché il gate B lo rifiuta dopo il merge (cita file del CRM, che con la base 51c9828f non sono più nel diff di sessione):

```
## VERDETTO: APPROVATO

Review #937-MV. Oggetto: il merge di origin/main 51c9828f nel ramo claude/mani-voce-firma, preparato ma non ancora committato, al secondo giro. Impronta sha256 del diff preparato: inizia con 35fcde239368. Non ho toccato i file preparati per il commit.

**Elementi controllati**
- `reports/stato_progetto.md:10` — riga «Immagine del CRM sull'icona». Il merge tiene la versione del ramo («PR #436 MERGIATA il 2-12, 078a32af») al posto di quella di main, che diceva ancora «da mergiare». Ho confrontato parola per parola: cambia solo lo stato del merge, il resto del contenuto di main c'è tutto. Esito: ok.
- `reports/stato_progetto.md` — riga «Token della dashboard… almeno 12 caratteri». È la riga di main con due cambi voluti: «PR #437 MERGIATA il 5-12, 51c9828f» e il verdetto del bot sulla #437 (V-1 bassa, V-2 e V-3 cosmetiche). Non manca niente rispetto a main. Esito: ok.
- `reports/stato_progetto.md` — riga «Firma Ed25519». Cambi voluti: aggiunti la verifica esterna #438, il verdetto del bot su 19abf235 e «Mergiata nel ramo della #435 il 5-12». Ho controllato anche una frase tolta: «solo i 20 NO più recenti in 8 giorni si ricontrollano». La rimozione è giusta, perché quel limite (H1) è stato chiuso dalla #438; la frase ora dice «al 4/12, prima della #438». Esito: ok. Nota cosmetica: doppio spazio in «(al 4/12, prima della #438):  F5».
- R-936MV-1 chiusa: la riga «Notte 29→30 novembre» del file preparato contiene «almeno 12 caratteri dalla decisione 23, diverse», come main.
- `modules/crm/server.py:66` e `modules/crm/scheda.py:43` — le due soglie (lunghezza minima del token e della password) valgono 12. I 7 file del CRM nel merge (`__main__.py`, `scheda.py`, `server.py`, `decisioni.md`, `guida.md`, `installa.sh`, `test_unit_crm.py`) sono identici a quelli di main. `tests/test_unit_crm.py`: 226 passed. Esito: ok.

**Confronto riga per riga di stato_progetto.md (comm, righe uniche)**
- Righe di main che mancano nel merge: solo le versioni vecchie, «da mergiare», delle righe «Immagine del CRM» e «Token… 12». Sono sostituite dalle versioni marcate MERGIATE.
- Righe del ramo che mancano nel merge: le versioni vecchie di «Firma Ed25519» (cambiata di proposito), «Notte 29→30» e «Scheda clienti… almeno 16». Le ultime due sono sostituite dalle versioni di main con 12.
- Righe nuove, che non stanno in nessuno dei due lati: solo le due modificate di proposito, cioè «Firma» e «Token/#437».
- Quindi nessuna riga persa oltre ai cambi voluti.

**Altri file**
- `memoria_revisore.md`: il merge è l'unione dei due lati. Le righe di main che mancano sono 0: ci sono anche le righe #921-CRM e la lezione che le segue.
- handoff, ultimo_report e diff_sessione: sono quelli del ramo, identici a HEAD.
- Non restano conflitti da risolvere.

**Cosa NON ho verificato**
- Suite completa: non l'ho lanciata, ho fatto girare solo `test_unit_crm`. Gli altri file del motore non sono cambiati rispetto al ramo, che è già stato revisionato.
- CI e bot sul commit di merge: non esistono ancora, il merge non è committato.
- Esecuzione reale sul Mac: non riproducibile qui.

**Memoria del revisore**
- Ho scritto io con Bash, in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md`, due righe: la #936-MV, recuperata con nota del ritardo dovuto al rifiuto dei permessi, e la #937-MV.
- Le righe sono nella cartella di lavoro ma non sono aggiunte al commit: vanno incluse nel commit di merge (`git add` di quel file). Non ho committato, come richiesto.
```

Verdetto #937-MV RIEMESSO dal revisore per il gate B (stesso esito, citazioni di codice del diff di sessione; fine-task §«Gate B rosso su un verdetto»):

## VERDETTO: APPROVATO

Review #937-MV (riemissione per il gate B, stessa sostanza). Oggetto: secondo giro sullo stesso merge di origin/main 51c9828f in claude/mani-voce-firma, oggi committato come 92e48e40.

**Elementi controllati**
- `modules/sviluppo/firma.py:270` — `verifica(...)` della firma dei COMANDO. Rischio: il secondo giro di risoluzione tocca il codice della #435. Esito ok: identico a 19abf235.
- `modules/sviluppo/esecutore.py:137` — `richiesta_firmata(...)`. Rischio: come sopra. Esito ok: identico a 19abf235.
- `modules/sviluppo/cassetta.py:244` — `_scrivi_stato(...)`. Esito ok: identico a 19abf235. Fuori dal CRM, a HEAD il diff rispetto a 19abf235 su `modules/`, `gas.py` e `tests/` è vuoto.
- `modules/crm/server.py:66` e `modules/crm/scheda.py:43` (contesto) — le due soglie valgono 12. I 7 file del CRM sono identici a main. `test_unit_crm`: 226 passed. Esito ok.
- `reports/stato_progetto.md:10` — riga «Immagine del CRM sull'icona». Il merge tiene la versione del ramo, con la #436 MERGIATA, e il contenuto di main c'è tutto. Esito ok.
- R-936MV-1 chiusa: la riga «Notte 29→30» contiene «almeno 12 caratteri dalla decisione 23», come main.
- Le righe «Token… 12» (#437 MERGIATA, finding del bot) e «Firma Ed25519» (verifica esterna #438, frase H1 tolta perché H1 è chiuso) hanno solo cambi voluti. Il confronto con `comm` non trova nessuna riga persa oltre a questi. Nota cosmetica: doppio spazio in «(al 4/12, prima della #438):  F5».
- `.claude/agents/memoria_revisore.md:2006` — l'unione dei due lati: le righe di main che mancano sono 0. Esito ok.

**Cosa NON ho verificato**: la suite completa (ho rilanciato solo `test_unit_crm`; il resto del motore è identico al ramo già revisionato), la CI e il bot sul commit di merge, l'esecuzione reale sul Mac (non riproducibile qui).

## VERDETTO: APPROVATO

Review #938-MV: merge in staging di origin/main 24acdd1a (la #441) nel ramo claude/mani-voce-firma. HEAD è ee8f4943 e la base comune è 51c9828f.

Elementi esaminati:
- `modules/sviluppo/cassetta.py:669` — è il codice della #435 (`{**riscritti, **mem_r}`, chiusura di R-934MV-1). Rischio: che il merge riporti la versione di base. Ho controllato il blob: quello in staging è uguale a quello di HEAD. Esito: ok.
- `modules/sviluppo/cassetta.py:614` — `coppie_da_difendere`, la difesa dei NO della #435. Stesso rischio, stesso controllo. Ho controllato anche `modules/sviluppo/firma.py` e `modules/gate/gate.py`: tutti e tre in staging sono uguali a HEAD. In generale nessun file toccato solo dal ramo è diverso da HEAD. Esito: ok.
- `modules/crm/__main__.py:106` — messaggio di STOP con `server.TOKEN_MIN`, già revisionato al #922-CRM. Rischio: che la risoluzione del merge lo alteri. Il blob in staging è uguale a main. Lo stesso vale per `tests/test_unit_crm.py:991`, `.claude/settings.json:13`, `CLAUDE.md:17`, `reports/crm/decisioni.md` e `reports/report_notte.md`. `tests/test_unit_crm.py` sull'indice: 227 passed. Esito: ok.
- `reports/stato_progetto.md:9` — blocco in conflitto. Confronto riga per riga calcolato come base + modifiche del ramo + modifiche di main:
  - restano solo i 3 cambi voluti;
  - riga #441: «MERGIATA il 6-12, 24acdd1a» e verdetto del bot sulla #441 (V-1 e nota su `scripts/crm/installa.sh:62`);
  - riga token: presa da main («6-12» è giusto, perché il merge 51c9828f è del 6-12 alle 23:22 +0100; il «5-12» del ramo era sbagliato). Contiene «rilanciato dall'operatore il 6-12» e la V-2 del bot #437 data per chiusa dalla #441;
  - riga #436: presa dal ramo (MERGIATA, 078a32af).

  Niente si perde: dalla vecchia riga token del ramo il dettaglio della V-2 resta sulla riga della #441. Esito: ok.
- `.claude/agents/memoria_revisore.md` e `reports/bacheca.md` — unione dei due lati. Rischio: righe perse o duplicate. Il confronto riga per riga dà zero differenze dall'atteso. In bacheca l'ordine è giusto: prima la notizia CRM del 6-12, poi le due del ramo. Esito: ok.
- handoff, ultimo_report e diff_sessione: in staging sono uguali a HEAD (versione del ramo), come dichiarato. Esito: ok, vanno riscritti al fine-task.

Nota sul metodo: `comm` su file con righe duplicate (righe vuote, «Riserve aperte:», `>`) segnala falsi «nuovi». Per questo ho fatto il controllo definitivo per multiinsieme a tre vie: tutti e due i lati e la base, contando quante volte compare ogni riga.

Rischi non verificati:
- Suite completa non rilanciata da me: ho girato solo `tests/test_unit_crm.py` (227 passed). Per cassetta, esecutore e gate mi fido dei 1411 passed dichiarati, perché i loro blob sono identici a HEAD e quindi già testati.
- Comportamento sul Mac non verificato (il rilancio di `installa.sh` del 6-12 è un'affermazione dell'operatore riportata).
- Contenuto dei report di sessione non giudicato: li riscrivete al fine-task.

Riga di memoria: ho scritto la #938-MV in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md` con lo strumento di modifica. La modifica è solo nel working tree: indice non toccato, nessun commit, `commit_memoria_revisore.sh` non eseguito, come richiesto. Va aggiunta all'indice prima del commit del merge.

## §5 DELTA TEST DEL MOTORE

- `tests/test_unit_esecutore.py` e `tests/test_unit_cassetta.py`: test della firma (2/12) e delle correzioni V-2…V-7 (4/12): RICHIESTA senza firma, modificata, copiata su un'altra issue, di un altro repo o chiave, di un altro login; NO che vince in 5 forme; comando per un altro ESITO; orologio del Mac indietro; ramo, fork e neutral in `controlli_pr`; conferma a voce; file di stato al livello 3; diniego a voce senza `rispondi_merge` (R-920MV-2).
- Su ecdf080c: esecutore, cassetta, esiti, verifica_bot, telegram_voce, richieste e gate `2127 passed`.
- Su d21569ec (N-1…N-4): cassetta, esecutore ed esiti `405 passed`; esiti, verifica_bot, telegram_voce, richieste e gate `1840 passed`; `tests/test_unit_voice_server.py` `249 passed`; runner del kernel `=== RIEPILOGO: 1225 PASS, 0 FAIL ===` (prima delle correzioni R-925/926; rilanciato dal revisore #926-MV con lo stesso esito). Revisore #922-MV: `tests/test_unit_crm.py` 226 passed.
- Su a468c572 (H1, H3, H4, H6): cassetta, esecutore, esiti, gate, richieste, telegram_voce e verifica_bot `2192 passed`; runner del kernel `=== RIEPILOGO: 1225 PASS, 0 FAIL ===` (sul primo giro; i giri dopo toccano solo la cassetta). Test nuovi: coppie per coppia e non per riga, NO difeso anche dopo un MERGIA nuovo, il NO giusto dopo 25 altri, avviso oltre il tetto delle coppie, un avviso all'ora con riscrittura a ogni giro, stato non scrivibile (riscrittura col tetto in memoria e avviso), stato salvato una volta e poi no (una sola riscrittura), allarme dopo 8 giorni.
- Su 8746aa74 (filtro G4 ristretto): gate, cassetta ed esecutore `1177 passed` (gate rilanciato dal revisore #932-MV: 850 passed).
- Su 6d76be75 (G1…G4, R-930MV-1/2): cassetta, esecutore, esiti, gate, richieste, telegram_voce e verifica_bot `2181 passed`; runner del kernel `=== RIEPILOGO: 1225 PASS, 0 FAIL ===`. Test nuovi: NO su richiesta chiusa, dopo un ESITO tappo, su ogni richiesta con un MERGIA per la PR; annulla che scrive il NO (anche su richiesta già chiusa); allarme su 7 cifre uguali; «VERSIONE NUOVA» e 16 cifre; niente MERGIA a voce dopo una versione già risposta; niente ciclo con stato non scrivibile; riprova dopo 10 minuti; NO riscritto e ricancellato; livello 3 per ombre e `modules/sviluppo/`; nomi in radice anche .pyc e .so.
- Su 32e9d69d (F1…F5, R-928MV-1): cassetta, esecutore ed esiti `416 passed` (rilanciati anche dal revisore #929-MV); runner del kernel `=== RIEPILOGO: 1225 PASS, 0 FAIL ===` (prima della piccola correzione R-928MV-1, solo dentro la cassetta). Test nuovi: codice casuale (avviso nuovo vuole il codice nuovo, codice vecchio rifiutato), NO su tutte le richieste, MERGIA ambiguo, niente domanda per PR già proposta o richiesta annullata, NO cancellato o modificato riscritto con avviso, NO dopo la scadenza, diniego con «annulla richiesta N», nomi in radice, `verifica` su richiesta chiusa o annullata.
- Runner del kernel (`python tests/test_unit_kernel.py`): su 1be1c7cc/ecdf080c `=== RIEPILOGO: 1223 PASS, 2 FAIL ===` (T100a e T100d: si aspettavano «Successo:» e senza chiave la richiesta ora è «non firmata»); con 5a33dfbb `=== RIEPILOGO: 1225 PASS, 0 FAIL ===` (rilanciato anche dal revisore #923-MV).

## §6 STATO CI

- 674239b5 (head remoto precedente): GitHub Actions partito con 24 minuti di ritardo (01:13 UTC); CI completata (check suite completed alle 01:28), verifica-bot `startup_failure` (il workflow non è partito: problema di GitHub, non della PR).
- 9296cfdb (pushato con f6451965, 1b0ae4fa, ecd5c3b8, c65e3d0e, d21569ec): CI in corso; verifica-bot `startup_failure` (run 47246026611). Dal 4/12 alle 00:11 UTC succede a OGNI run di verifica-bot nel repo (anche ramo della #436): problema di account o di GitHub Actions, non della PR; scritto in bacheca.
- 34c31bb1: unit-suite e handoff-check success; verifica-bot `startup_failure`.
- 1d4745cd: verifica esterna APPROVATO CON RISERVE (https://github.com/Gasss23/Gas/pull/435#issuecomment-7400044713): V-1 bassa chiusa in 8746aa74; V-2 bassa (verifica-bot in startup_failure, fuori dalla PR); V-3 cosmetica (§0 «quinta revisione»: riformulata).
- 37630b8d: unit-suite e handoff-check success; verifica-bot `startup_failure`.
- 78fbb31c: CI non letta alla scrittura.
- f52d21ea (#438): unit-suite e handoff-check success. 19abf235 (merge della #438 nel ramo): unit-suite e handoff-check success; verifica-bot ripartito il 6-12: neutral (macchina del bot), APPROVATO CON RISERVE (V-1 bassa conflitto con main → merge 92e48e40; V-2 bassa descrizione e stato → riallineati; V-3 cosmetica handoff → questo).
- 92e48e40: pushato insieme a cacec244. ee8f4943: unit-suite e handoff-check success; bot neutral APPROVATO CON RISERVE (V-1 bassa = H5 già dichiarato; V-2 cosmetica, testi vecchi); verifica esterna su cacec244 APPROVATO CON RISERVE (https://github.com/Gasss23/Gas/pull/435#issuecomment-7466535404: V-1 bassa runner del kernel non riprodotto offline, V-2 bassa `modules/__init__.py` al livello 2, V-3 cosmetica).
- 47259292 e questo commit: CI non ancora disponibile alla scrittura.
- 78fbb31c (commit di solo testo sulla #435, 4-12): unit-suite e handoff-check success; verifica-bot allora in `startup_failure` (ripartito il 6-12, vedi sopra).
- cacec244 (6-12): handoff-check success; bot APPROVATO CON RISERVE (neutral): V-1 bassa bacheca da aggiornare, V-2 bassa §6/§7 dell'handoff da allineare, V-3 cosmetica etichette — sistemate in questo commit di solo testo.

## §7 RISERVE APERTE

- Merge di main 51c9828f: R-936MV-1 chiusa. Verifica esterna #438: V-1 bassa (`_MEMORIA_NO` non si pota), V-2 bassa (oltre 50 coppie si scartano quelle col NO più vecchio), V-3 cosmetica. Bot sulla #437: V-1 bassa e V-2, V-3 cosmetiche (in stato_progetto). Nota di processo: nel giro #936 il revisore non ha potuto scrivere la sua riga di memoria (rifiuto dei permessi); l'ha scritta lui nel giro #937 (d7da3f73).
- PR H1, H3, H4, H6 (a468c572): R-933MV-1, R-933MV-2 e R-934MV-1 chiuse. Nota cosmetica #935-MV: in `_MEMORIA_NO` `tentati` e `riscritti` non si potano (crescita trascurabile). H2 e H5 restano dichiarate nel LIMITE.
- 5ª revisione di sicurezza #435 (tutte basse): H1, H3, H4, H6 chiuse dalla #438 (a468c572, mergiata nel ramo il 5-12: NO difesi per coppia, fino a 50 coppie con avviso; riscrittura anche senza stato; un avviso all'ora per coppia; SHA ricordati 30 giorni). Restano dichiarate nel LIMITE H2 (finestra larga a Mac spento) e H5 (scrittura firmata in codice che Gas carica).
- Quarta revisione di sicurezza #435: G1…G4 chiuse in 6d76be75; R-930MV-1 e R-930MV-2 chiuse nello stesso commit (R-930MV-2 come riga del LIMITE: con la issue bloccata il NO non si scrive, Gas lo dice ma non riprova). LIMITE: ESITO, stato aperta/chiusa ed etichetta non sono firmati; un MERGIA già firmato torna valido se si riapre una richiesta o si toglie un ESITO tappo, finché l'operatore non dice «no N» o «annulla richiesta N». Nota: G1(4) facoltativo (Gas che ricorda l'ultimo ESITO dopo un MERGIA) non fatto. Note basse della 4ª revisione non toccate: NO riscritto dopo un ESITO arrivato nel frattempo (sicuro, confonde); `_rispondi_una` non ricontrolla PR e «quando» (innocuo).
- Terza revisione di sicurezza #435: F1…F5 e note chiuse in 32e9d69d; R-928MV-1 chiusa nello stesso commit. Aperte, basse (al 4/12; il limite dei 20 NO è superato dalla #438): per i nomi in radice (F5) c'è solo il test, niente livello 3 nel cancello; codice diverso solo dal precedente (collisione con uno più vecchio circa 1 su 8 milioni); un commento cancellato che GitHub restituisse con un codice diverso da 404 non verrebbe riscritto (non verificato); cosmetica #929-MV: docstring di `_ricontrolla_no` dice ancora solo «manca». Finestra fra cancellazione o modifica di un NO e il ricontrollo: dichiarata nel LIMITE.
- Seconda revisione di sicurezza #435: N-1…N-4 chiuse. R-924MV-1 (era il blocco), R-924MV-2, R-925MV-1, R-925MV-2, R-926MV-1: chiuse in d21569ec. Aperta R-927MV-1 cosmetica: la frase a voce di un ESITO vecchio o senza firma valida dice ancora «ti ho chiesto su Telegram se mergiarla» (nessun rischio per il merge). Limite dichiarato (#924-MV): `verifica` e `scegli` li lancia la sessione stessa; contro i commenti iniettati resta la regola del prompt; il controllo che non si aggira è in `comando_merge`.

- Revisione di sicurezza #435: V-1…V-7 chiuse (V-1 come documentazione e decisione per l'operatore, §0 punto 1).
- R-920MV-1 bassa: annullata, PRESA ed ESITO non sono firmati: una richiesta annullata o finita può ripartire per chi ha scrittura sul repo delle richieste, anche con due login diversi (R-921MV-1); il passo 0 impedisce che finisca in un merge senza un MERGIA firmato nuovo. Scritto nel piano §7.
- Non verificato: che GitHub restituisca il corpo della issue identico fra creazione e letture (se no, le richieste non partono: fail-closed); da provare al primo uso reale.
- Cosmetica #920-MV: una issue modificata dopo la firma non parte e il motivo resta solo nell'output dell'esecutore.
- Bot #435 su c2e0b592 (2/12): V-1 bassa (cancellazione di un NO e di un ESITO con login uguali) superata da V-4 e V-5; V-2 bassa (il test della chiave fuori portata non copre ogni strumento) aperta.
- R-915MV-1 e R-915MV-2 cosmetiche; R-911MV-3 (test della .pub assente da aggiornare nella PR della chiave).
- R-923MV-1 e R-923MV-2 basse (test del kernel): la preparazione della chiave di prova sta fuori dal try interno di T100 (un errore lascerebbe `_http` e `GAS_FIRMA_CHIAVE` cambiati per i blocchi dopo) e la cartella temporanea della chiave di prova non viene cancellata.
- R-922MV-1 CHIUSA nello stato. R-908MV-1 bassa (decide l'operatore).

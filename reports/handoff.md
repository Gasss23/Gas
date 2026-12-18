# HANDOFF — Dossier di fine sessione

**Sessione:** 2026-12-18 — frasi e conti veri nel resoconto del mattino e in /coda (richiesta di M1; sotto-chat di M1)

---

## §0 DECISIONI UMANE RICHIESTE

1. Merge della PR #517 (https://github.com/Gasss23/Gas/pull/517) secondo CLAUDE.md §10 (numero e URL dalla risposta di `gh api repos/Gasss23/Gas/pulls`, POST del 18-12). La mergia M1.
2. Dopo il merge, sul Mac: `git pull` in `~/Gas` e riavvio del bot Telegram e del server voce (cambia `modules/sottofondo/`).

---

## §1 SCOPE & ESITO FETTE

- **Fetta 1 — la pausa porta la causa; frase vera nel mattino e in /coda (bot e verifica esterna #516 V-1, R-1038-515-2)**: `FATTA`
- **Fetta 2 — niente «fine» nel futuro nel resoconto (bot e verifica esterna #516 V-2)**: `FATTA`
- **Fetta 3 — in coda solo i compiti firmati nel resoconto (bot #516 V-3)**: `FATTA`
- **Fetta 4 — rifiuto subito di `metti_in_fila` col registro illeggibile (bot #515 V-1); avviso col modo di ripartire; docstring di `avvia_prossimo` (bot #515 V-2)**: `FATTA`
- **R-1040-1/2/3/4**: `DEFERITA — basse e cosmetiche, nello stato per decisione di M1`

---

## §2 GIT DIFF --STAT (sessione)

BASE = 57f1bfec (main dopo il merge della #516; il ramo nasceva sulla #516 ed è stato riallineato con rebase).

```
 .claude/agents/memoria_revisore.md |  3 +++
 modules/notte/notte.py             |  6 ++++--
 modules/sottofondo/__init__.py     | 53 ++++++++++++++++++++++++++++++++++++++++-------------
 reports/diff_sessione.md           | 15 +++++++--------
 reports/handoff.md                 | n/d
 reports/stato_progetto.md          | 13 +++++++------
 reports/ultimo_report.md           | 26 +++++++++++++-------------
 tests/test_unit_notte.py           | 26 +++++++++++++++++++++-----
 tests/test_unit_sottofondo.py      | 24 ++++++++++++++++++++++++
```

NB: la riga di `reports/handoff.md` porta `n/d` (il suo conteggio non è misurabile mentre si scrive) e la riga di totale è tolta (regola «n/d», decisione dell'operatore del 2026-10-24).

## §3 GIT LOG --ONELINE (sessione)

```
c3dab91f notte e sottofondo: frasi e conti veri nel resoconto del mattino e in /coda
258bda88 chore(revisore): memoria review #1040 — APPROVATO CON RISERVE
```

NB: il commit di fine-task che contiene questo file non compare in questo log, per costruzione. Prima del rebase i due commit erano 10f75238 (= c3dab91f) e 53c6b964 (= 258bda88), sopra 343a563e (testa della #516, poi mergiata con 57f1bfec): contenuto invariato, rebase senza conflitti; le righe citate nel verdetto valgono anche a HEAD.

## §4 VERDETTO DEL REVISORE (per commit motore)

Commit c3dab91f (= 10f75238 prima del rebase): review #1040, verdetto integrale:

## VERDETTO: APPROVATO CON RISERVE

**Review #1040.** Ho rivisto il diff staged sul ramo `claude/notte-resoconto-frasi`, sopra 343a563e: 4 file, +89/−20. Lo sha256 del diff è d8296a54, uguale prima e dopo la review, e il worktree coincide con l'indice. Ho letto tutto quanto richiesto: CLAUDE.md (sez. 5, 8, 9, lista bianca), le voci #515 e #516 di reports/stato_progetto.md e la mia memoria. Nel diff non ci sono antipattern del Wall of Shame: nessun taglio della history, nessun output di tool simulato. Cap delle 10 iterazioni, cap degli 8k e `_get_window` non sono toccati.

**Elementi esaminati**
- modules/sottofondo/__init__.py:1431 — `metti_in_fila` rifiuta con REGISTRO_ILLEGGIBILE se `_eseguiti` dà None. Il controllo sta prima del lock e prima di qualsiasi scrittura. Rischi esaminati:
  - un compito accettato con una promessa falsa;
  - file lasciati a metà;
  - un registro assente (vuoto) scambiato per illeggibile: il test usa `is None`.

  L'ho eseguito direttamente sull'indice esportato chiamando `GasKernel._in_fila_sottofondo`: il rifiuto arriva al modello così com'è e nessun file nuovo viene scritto. — ok
- modules/sottofondo/__init__.py:1531 — solo il ramo del registro di `avvia_prossimo` scrive `motivo="registro"`, e l'avviso parte subito dopo, nel `finally`. Così, quando `pausa_registro` è vero, la frase «vedi l'avviso di Gas» è vera. Anche «poi basta un tuo messaggio» è vero: `controlla(operatore=True)` toglie la pausa a ogni turno, vedi modules/sottofondo/__init__.py:1103. — ok
- modules/sottofondo/__init__.py:1394 — `_pausa_per_registro` usa `_leggi`, che non solleva mai eccezioni, e restituisce un bool. Una pausa vecchia, senza motivo, vale «compito fallito». Il codice è giusto, ma questo caso non ha test (R-1040-1). — riserva
- modules/sottofondo/__init__.py:2149 — la finestra ora è `limite <= fine <= adesso + 120`, quindi una «fine» nel futuro non conta più. Coperto da a8 (+3600) e a9 (inf). — ok
- modules/sottofondo/__init__.py:2152 — «in coda» conta solo i compiti con `compito_firmato`, che usa `crea=False`: il resoconto non crea la chiave e resta in sola lettura. Però /coda conta ancora tutto (R-1040-2). — riserva
- modules/notte/notte.py:582 — la notte sceglie tra due frasi fisse con `is True`. Il test con «sì» fissa la scelta, e la lista bianca è rispettata: solo frasi fisse e numeri. — ok
- tests/test_unit_sottofondo.py:3977 — il test controlla tre cose: il rifiuto senza file nuovi, il motivo «registro» nel file della pausa, e la frase vera in /coda e nell'avviso. Il compito resta in attesa. — ok

**Test che ho lanciato io:** notte + sottofondo 641 passed; cassetta + voce_ascolto + telegram_voce 858 passed; kernel 1438 PASS, 0 FAIL. Le righe [agent-proxy] (host «x» e cas-server.xethub.hf.co) non le attribuisco al diff, come da lezione in memoria.

**Mutanti miei,** girati sull'indice esportato in /tmp/claude-0/s/503663808920/scratchpad/rev1040, senza toccare il worktree:
- E, rifiuto tolto: UCCISO.
- A, pausa vecchia letta come «registro»: VIVO.
- C, `pausa_registro` senza `bool(fila)`: VIVO, equivalente.
- D, margine 120→0: VIVO, quasi equivalente.

**Finding**
1. **R-1040-1 BASSA** — il caso della pausa scritta prima dell'aggiornamento (file con il solo «dal», per esempio una pausa già presente sul Mac al momento del pull) è promesso dalla docstring di `_pausa_per_registro` ma non ha test. Il mutante `dati.get("motivo", PAUSA_REGISTRO)` sopravvive. Rimedio: scrivere a mano `{"dal": ...}` nel file della pausa e verificare che `elenco_coda` dica «compito non riuscito».
2. **R-1040-2 BASSA** — /coda (`elenco_coda`, modules/sottofondo/__init__.py:1612) conta ed elenca ancora anche i file in attesa non firmati, mentre il mattino conta solo i firmati. Il mattino rimanda a /coda e i due numeri possono essere diversi. Finché il registro è rotto, `_fila_valida` non gira e i non firmati restano in fila.
3. **R-1040-3 COSMETICA** — i mutanti C e D sono equivalenti, e `math.isfinite` ora è superfluo: il doppio limite esclude già nan e inf. Va bene tenerlo come difesa.
4. **R-1040-4 COSMETICA** — tre punti:
   - una riga di docstring di 131 caratteri (modules/sottofondo/__init__.py:2126);
   - il motivo «compito» è scritto come testo letterale, mentre l'altro motivo è la costante `PAUSA_REGISTRO`;
   - con la chiave rovinata, `_leggi_chiave` scrive un warning per ogni file in fila, ora anche dal resoconto della notte.

**Rischi esplicitamente esclusi**
- Resa del messaggio in un Telegram vero e comportamento sul Mac o su VPS: non riproducibili qui.
- Il kernel non ha un test di round-trip specifico per REGISTRO_ILLEGGIBILE. L'ho coperto con un'esecuzione diretta del passaggio, che è generico (`if ident is None: return rifiuto`).
- Riserva già nota e aperta, non di questa fetta (R-1038-515-1): l'avviso riparte a ogni messaggio dell'operatore. Quando le notifiche del giorno sono finite, la pausa non viene rimessa, e allora il mattino e /coda non dicono la causa.

**Memoria:** ho aggiunto in coda a /home/user/Gas/.claude/agents/memoria_revisore.md la riga contatore #1040 e una lezione nuova: per un campo nuovo in un file di stato, testare anche la forma vecchia del file. L'ho committata con `scripts/commit_memoria_revisore.sh` nel commit 53c6b964, che contiene solo quel file. Il diff staged non è cambiato (sha256 d8296a54).

## §5 DELTA TEST DEL MOTORE

- Kernel (`tests/test_unit_kernel.py`, script): 1438 PASS, 0 FAIL (prima e dopo).
- `tests/test_unit_sottofondo.py`: un test nuovo (rifiuto col registro illeggibile, causa della pausa, frase di /coda e dell'avviso).
- `tests/test_unit_notte.py`: test del resoconto e delle righe aggiornati (fine nel futuro e infinita, in coda solo firmati, causa della pausa, frase del registro).
- notte + sottofondo + Telegram voce + cancello: 1708 passed (1707 prima della fetta).
- Mutanti miei (script /tmp/claude-0/s/503663808920/scratchpad/mut_frasi.py): 9 su 9 fermati.
- Nessun FAIL.

## §6 STATO CI

- c3dab91f, 258bda88: pushati insieme per aprire la PR; run del push in corso o non ancora disponibile alla scrittura dell'handoff; 258bda88 non avrà una run propria.
- Commit di fine-task che contiene questo file: run non ancora disponibile alla scrittura dell'handoff.
- verifica-bot: parte con l'etichetta `verifica`, messa dopo questo commit.

## §7 RISERVE APERTE

- R-1040-1 BASSA: la pausa scritta prima dell'aggiornamento (solo «dal») vale «compito fallito»: codice giusto, senza test.
- R-1040-2 BASSA: /coda conta ed elenca ancora i file in attesa non firmati; il mattino solo i firmati.
- R-1040-3 COSMETICA: mutanti equivalenti; `math.isfinite` ormai superfluo.
- R-1040-4 COSMETICA: riga di docstring di 131 caratteri; motivo «compito» come testo; un warning per file in fila con la chiave rovinata, anche dal resoconto.
- Restano aperte (non di questa fetta): R-1038-515-1 (l'avviso del registro illeggibile riparte a ogni messaggio dell'operatore e consuma il tetto delle notifiche; finite le notifiche la pausa non si rimette e mattino e /coda non dicono la causa).
- Chiuse: bot e verifica esterna #516 V-1 e V-2, bot #516 V-3, bot #515 V-1 e V-2, R-1038-515-2 (frase di /coda), la parte «come ripartire» della V-2 della verifica esterna #515.

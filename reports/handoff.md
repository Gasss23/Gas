# HANDOFF — Dossier di fine sessione

Sessione: ramo `claude/nifty-galileo-3k7kbm`, ripartito da main `078a32af` dopo il merge della PR #436 (3–4 dicembre).
Fetta piccola, decisione dell'operatore: minimo di 12 caratteri per il token della dashboard e per la password della scheda.

## §0 DECISIONI UMANE RICHIESTE

1. **Merge della PR.** Tocca `scripts/crm/`, quindi il check `verifica-bot` dà `neutral`: il merge lo decide l'operatore («mergia»).
2. **Rischio accettato (decisione 23).** L'agente ha sconsigliato di abbassare la password della scheda: il PDF sta in
   iCloud e chi lo prende può provare password senza limiti. L'operatore ha deciso «metti tutti e due a 12».
3. **Dopo il merge, sul Mac:** `cd ~/Gas && git pull && source .venv/bin/activate && bash scripts/crm/installa.sh`
   (con il token di 13 caratteri ora il CRM riparte, prende il token nuovo e mette l'icona).

## §1 SCOPE & ESITO FETTE

1. **Token della dashboard:** `TOKEN_MIN` da 16 a 12 in `modules/crm/server.py`; messaggi di `__main__.py` e di
   `installa.sh` aggiornati (l'installer usa `server.token_da_env`). FATTA.
2. **Password della scheda:** `PASSWORD_MIN` da 16 a 12 in `modules/crm/scheda.py`; resta DIVERSA da quella delle copie
   cifrate. FATTA.
3. **Test:** confine 11 rifiutato / 12 accettato per entrambi. **Guida e decisioni:** minimi a 12, decisione 23.
4. **Perché:** il 3 dicembre sul Mac il token era di 13 caratteri, `installa.sh` si fermava al controllo del `.env`, il
   CRM restava col token vecchio («token errato») e l'icona non veniva messa.

## §2 GIT DIFF --STAT (sessione)

```
 .claude/agents/memoria_revisore.md |   2 +
 modules/crm/__main__.py            |   2 +-
 modules/crm/scheda.py              |   4 +-
 modules/crm/server.py              |   4 +-
 reports/crm/decisioni.md           |   4 +
 reports/crm/guida.md               |   8 +-
 reports/diff_sessione.md           |  15 +--
 reports/handoff.md                 | 270 +++++++++++++++----------------------
 reports/stato_progetto.md          |   5 +-
 reports/ultimo_report.md           |  25 ++--
 scripts/crm/installa.sh            |   2 +-
 tests/test_unit_crm.py             |  10 +-
 12 files changed, 159 insertions(+), 192 deletions(-)
```

## §3 GIT LOG --ONELINE (sessione)

```
952530df docs(fine-task): handoff col verdetto #921-CRM
c623ffc5 docs(fine-task): minimo a 12 — riserve #921-CRM sulla guida e sullo stato, report
1e08f9d5 chore(revisore): memoria review #921 — APPROVATO CON RISERVE
ef2e9b7d feat(crm): token della dashboard e password della scheda da almeno 12 caratteri (decisione 23)
```

## §4 VERDETTO DEL REVISORE (per commit motore)

Review #921-CRM (APPROVATO CON RISERVE), sul diff staged prima del commit: la prima sul diff completo, la seconda sul delta che risponde alle sue riserve. Verdetti integrali:

### Review #921-CRM

## VERDETTO: APPROVATO CON RISERVE

Review #921-CRM sul diff in stage del ramo `claude/nifty-galileo-3k7kbm`, partito da 078a32af: 7 file, +23/−11. Lo sha256 calcolato con `scripts/hash_diff_staged.sh` è `a4777b13668d8eb47550a695f54a344ed3c29632238ccf7b077df3cc274ba369`, uguale all'inizio e alla fine e uguale a quello che mi hai dato.

Letture obbligatorie fatte: CLAUDE.md §5, le voci CRM e scheda di `reports/stato_progetto.md`, la memoria (le lezioni #864, #865 e #866 sulla password della scheda).

Wall of Shame: il diff non tocca la history né i tool, quindi né slicing né simulazione.

Il merito della scelta (12 invece di 16) è dell'operatore e non l'ho giudicato. Ho controllato i punti da (a) a (d).

**Elementi del diff esaminati**

- `modules/crm/server.py:66` — `TOKEN_MIN = 12`.
  - Rischio: altri controlli sulla lunghezza del token.
  - Esito: ok. L'unico controllo è `modules/crm/server.py:1038` (`len(t) >= TOKEN_MIN`). Anche l'installer passa da lì (`server.token_da_env` in `scripts/crm/installa.sh:53`, contesto).
- `modules/crm/scheda.py:43` — `PASSWORD_MIN = 12`.
  - Rischio: confine incoerente tra i due controlli.
  - Esito: ok. Si usa in `modules/crm/scheda.py:127` (`password()`) e in `modules/crm/scheda.py:141` (`motivo_spenta()`), tutti e due `<`, quindi 12 è accettato. Il controllo «diversa dalle copie» resta a tempo costante (`modules/crm/scheda.py:130`, intatto). `copia_cifrata.PASSWORD_MIN` era già 12 (`modules/crm/copia_cifrata.py:45`, contesto).
- `modules/crm/__main__.py:106` e `scripts/crm/installa.sh:62` — messaggi «almeno 12 caratteri».
  - Rischio: messaggi non allineati.
  - Esito: ok, ma il numero è scritto a mano invece di usare la costante (vedi le cosmetiche).
- `tests/test_unit_crm.py:606` (11 rifiutato, 12 accettato per il token) e `tests/test_unit_crm.py:3414` / `tests/test_unit_crm.py:3419` («corta-11-ch» rifiutata, «dodici-12345» accettata). Ho contato i caratteri: sono 11 e 12.
  - Rischio: test che non colgono il ritorno a 16.
  - Esito: ok. Ho provato i mutanti su una copia dell'indice:
    - token: `TOKEN_MIN` a 16, 13 e 11, e `>` al posto di `>=` → tutti fanno fallire il test;
    - scheda: `PASSWORD_MIN` a 16, 13 e 11, e `<=` sia in `password()` sia in `motivo_spenta()` → tutti fanno fallire il test;
    - sopravvive solo il minimo 11 dentro `password()`. È equivalente: `_aggiorna` chiama prima `motivo_spenta()` (`modules/crm/scheda.py:415`), e `password()` ha solo quei due chiamanti. La duplicazione c'era già prima di questo diff.
- `reports/crm/decisioni.md:59` — decisione 23 con il rischio accettato.
  - Rischio: rischio descritto in modo poco onesto.
  - Esito: ok. Dice chiaramente che il PDF in iCloud si prova senza limiti, che una password corta si indovina più in fretta, e che l'agente aveva sconsigliato. È vero che la dashboard resta protetta dal blocco dopo 10 tentativi (`modules/crm/server.py:206`).
- `reports/crm/guida.md:23` — passo del token nella guida.
  - Esito: riserva (R-921-1).

**Punto (b): le altre difese restano intatte**

Il diff non tocca nessuna di queste, e i test relativi passano:
- `MAX_FALLITI=10`, finestra 600 s, `BLOCCO_S=900` (`modules/crm/server.py:67`);
- `hmac.compare_digest` sul token (`modules/crm/server.py:110`);
- `bind_locale` (solo 127.0.0.1) e il filtro Host `*.ts.net`;
- password della scheda diversa da quella delle copie, anche normalizzata. Il test sull'uguaglianza resta in `tests/test_unit_crm.py:3412`.

**Punto (a): punti che dicono ancora 16**

- Codice, script, test e interfaccia web: nessuno. `modules/crm/web/app.js:119` non ha `minlength`; `telefono.sh` e `spegni.sh` non hanno messaggi sulla lunghezza.
- Restano solo nei report fuori dallo stage (riserva R-921-3 e cosmetiche).

**Prove**

- 226 passed su `tests/test_unit_crm.py`, eseguiti sull'indice esportato.
- La parte CRM dei test del kernel dà 1228 PASS e 1 FAIL (T93a, percorso di `gas_debug.log`). Lo stesso FAIL esce identico anche sulla copia di HEAD: è un effetto dell'ambiente (copia in una cartella temporanea), non del diff.

**Finding**

Nessun finding ALTA o MEDIA.

- **R-921-1 BASSA**: `reports/crm/guida.md:23` ha perso la parola «casuali». Prima: «almeno 16 caratteri casuali»; ora: «almeno 12 caratteri (decisione 23)». L'operatore ha chiesto di abbassare il numero, non di togliere l'indicazione che il token deve essere casuale, che conta più della lunghezza. Da rimettere («casuali» oppure «generati dal gestore di password»).
- **R-921-2 BASSA**: il consiglio «una frase non banale, niente nomi o date» sta solo in `reports/crm/decisioni.md:59`. Il paragrafo della guida dove si sceglie la password della scheda (`reports/crm/guida.md:41`) non lo riporta e non dice che il rischio è stato accettato. Basta una frase.
- **R-921-3 BASSA**: `reports/stato_progetto.md:10` (passi sul Mac dopo il merge) e `reports/stato_progetto.md:12` dicono ancora «almeno 16 caratteri». Vanno allineati nel commit dei report di fine task. Non è dannoso, perché 16 caratteri vanno comunque bene, ma è incoerente.
- **COSMETICHE**:
  - «12» scritto a mano in `modules/crm/__main__.py:106` e `scripts/crm/installa.sh:62`: per questo una soglia va cambiata in tre punti; si potrebbe usare `server.TOKEN_MIN` almeno in `__main__.py`;
  - la decisione 22 (`reports/crm/decisioni.md:55`) e `reports/report_notte.md:10` (report storico del 30-11) dicono 16 senza rimando alla decisione 23;
  - in `reports/crm/guida.md:23` ci sono due parentesi di fila;
  - la riga 9 del docstring di `modules/crm/scheda.py` è lunga 110 caratteri.

**Cosa NON ho verificato**

- Il comportamento sul Mac vero, cioè `installa.sh` con un `.env` che ha un token di 12–15 caratteri e lo sblocco del PDF da 12 caratteri con l'app File dell'iPhone. Motivo: il Mac non è collegato a questa sessione. Per il token l'ho provato solo attraverso `token_da_env` e il test dei codici di uscita dell'installer.
- Il tempo reale per indovinare offline una password da 12 caratteri sul PDF R6 con una GPU: non l'ho misurato, la scelta è dell'operatore.

**Memoria**

Ho aggiunto in coda a `/home/user/Gas/.claude/agents/memoria_revisore.md` la riga `#921-CRM` e una lezione: quando si cambia una soglia di sicurezza, confrontare la guida parola per parola, perché insieme al numero può sparire un aggettivo che conta. Il file è fuori stage e non è committato. Non ho creato `.claude/.review_ok` e non ho lanciato `commit_memoria_revisore.sh`.

**File toccati dal diff**

- /home/user/Gas/modules/crm/server.py
- /home/user/Gas/modules/crm/scheda.py
- /home/user/Gas/modules/crm/__main__.py
- /home/user/Gas/scripts/crm/installa.sh
- /home/user/Gas/tests/test_unit_crm.py
- /home/user/Gas/reports/crm/guida.md
- /home/user/Gas/reports/crm/decisioni.md

## §5 DELTA TEST DEL MOTORE

- `tests/test_unit_crm.py`: **226 passed** (stessi test, con i confini nuovi: 11 rifiutato, 12 accettato).
- Kernel non toccato.

## §6 STATO CI

Al momento della scrittura la CI di questo commit non è ancora partita: lo stato vivo è sulla pagina della PR.

## §7 RISERVE APERTE

- **Rischio accettato dall'operatore (decisione 23):** password della scheda da 12 caratteri, più facile da indovinare
  se qualcuno prende il PDF da iCloud.
- Restano le riserve delle PR #423 e #436 in `reports/stato_progetto.md`.

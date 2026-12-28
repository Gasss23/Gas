# Ultimo report — 2026-12-28 — comandi sul Mac, fetta 4: le modifiche fatte da Gas arrivano su Telegram (PR #562)

## DECISIONI UMANE RICHIESTE

1. Merge della PR #562 (https://github.com/Gasss23/Gas/pull/562). La #560 è su main dal 28-12 (39a7086d); questa contiene per intero la #561, che da sola non si può mergiare (`verifica-bot` rosso, due MEDIE corrette solo qui): basta mergiare questa. È una fetta di sicurezza e tocca `scripts/`: `verifica-bot` sarà neutral, quindi il merge lo decide l'operatore (CLAUDE.md §10). Il secondo passaggio di M1 è sulla testa 26f0c55a; dopo sono entrate **due modifiche al codice**: 9115e473, dalla #561 (la sonda prova anche le cartelle temporanee degli utenti e il volume dati, `modules/gabbia/__init__.py`), e cb4246de (`_innocuo` in `modules/gabbia/lavoro.py`, la lamentela di git tagliata non lascia un pezzo del token). Se riguardarle lo decide M1.
2. «Fermati» a voce (decisione 5): tocca `modules/voice/`, zona della chat Voce. M1 deve assegnarlo a quella chat o autorizzare questa.

## Esito

- **Modifiche all'operatore**: `FATTA`. Alla fine di un lavoro chiesto da Telegram arriva il messaggio e, come file allegato, le modifiche. Arrivano in privato e solo a chi ha chiesto il lavoro. La base del confronto e l'elenco dei file li dà Gas, non chi ha lavorato. Avvisi se ci sono caratteri invisibili, file che non si leggono o file nuovi esclusi da `.gitignore`. Dal terminale non esce niente.
- **Arresto**: `FATTA`. Finestra del Terminale chiusa e spegnimento valgono come `ferma`. Se il processo che seguiva il lavoro è morto, `ferma` uccide quello che girava ancora e lo dice. «/sblocca» vale solo scritto da solo.
- **Note basse** delle review #1108-G e #1111-G e della verifica esterna sulla #561: `FATTE`.
- **Riallineamento a main** (#544, #542, #555) attraverso #560 e #561: `FATTA`. Conflitti solo nei report e nella memoria del revisore.
- **Ultime note di #1121-G e #1122-G**: `FATTE`. `/coda` e «a che punto sei?» dicono anche se c'è un lavoro nella gabbia; le suite non vedono e non fermano un lavoro vero.
- **Secondo riallineamento a main** (#556, #558) attraverso #560 e #561: `FATTA`.
- **Due note cosmetiche** (R-1126G-1, R-1128G-1): `FATTE`. La lamentela di git tagliata non può più lasciare un pezzo del token.
- **Terzo riallineamento a main**, dopo il merge della #560 (28-12): `FATTA`, nessuna differenza nei file.
- **Quarto riallineamento a main**, dopo la #559 (solo documenti di controllo): `FATTA`, nel codice nessuna differenza.
- **«Fermati» a voce**: `DEFERITA — zona di un'altra chat, da assegnare`.
- **Token di Gas e PR aperta da Gas**: `DEFERITA — fetta 5`, serve il token GitHub dedicato e la regola di merge (§8 della proposta).

Review:
- #1109-G: APPROVATO CON RISERVE. Due MEDIE: chi lavorava nella gabbia poteva spegnere l'avviso sui caratteri invisibili, con nomi di file lunghissimi o con un `.gitattributes`. Corrette.
- #1112-G e #1113-G: APPROVATO CON RISERVE, solo basse e una cosmetica. Corrette.
- #1114-G: APPROVATO CON RISERVE, tre basse e una cosmetica. Corrette.
- #1116-G: APPROVATO CON RISERVE. Una MEDIA: sul Mac una cartella `.GIT` maiuscola faceva sparire file nuovi. Corretta.
- #1117-G: APPROVATO CON RISERVE, una cosmetica.
- #1118-G: APPROVATO CON RISERVE. Una MEDIA: il `git` di Apple può scrivere avvisi innocui a ogni comando, e ogni lavoro sarebbe stato rifiutato. Corretta.
- #1119-G: APPROVATO CON RISERVE, una cosmetica.
- #1123-G (riallineamento): APPROVATO CON RISERVE, una bassa e una cosmetica nei report, corrette.
- #1124-G (ultime note): APPROVATO CON RISERVE, due basse nei test (suite del kernel non isolata; ricerca della porta senza limite), corrette. #1125-G, dopo le correzioni: APPROVATO.
- #1126-G (note delle verifiche esterne): APPROVATO CON RISERVE, una bassa in un report, corretta, e una cosmetica, corretta.
- #1133-G (quarto riallineamento): APPROVATO CON RISERVE.
- #1129-G (secondo riallineamento e due note cosmetiche): APPROVATO CON RISERVE, una bassa e una cosmetica solo nello stato, corrette.

Verifica esterna su 0a4f4f38 (https://github.com/Gasss23/Gas/pull/562#issuecomment-8086573718): **APPROVATO CON RISERVE**, due MEDIE. V-1: da dentro la gabbia si poteva falsificare la base del confronto e nascondere modifiche; ora la base la manda Gas. V-2: test instabile, CI rossa; la causa era nel codice (data del segno di arresto), corretta anche nella #561.

Secondo giro su bb6fe6db (https://github.com/Gasss23/Gas/pull/562#issuecomment-8087536672): **APPROVATO CON RISERVE**, una MEDIA: una cartella che la raccolta non riesce ad aprire faceva sparire modifiche senza dirlo; ora Gas lo dice. 

Terzo giro su c93a274a (https://github.com/Gasss23/Gas/pull/562#issuecomment-8100194906): **APPROVATO CON RISERVE**, nessuna ALTA o MEDIA. Due basse, corrette: un avviso innocuo di git faceva perdere tutto il lavoro (ora si raccoglie quello che si legge e Gas dice «da controllare»); le modifiche andavano a tutti gli ID Telegram ammessi (ora solo a chi le ha chieste, in privato). Due cosmetiche, corrette.

Verifica esterna sulla #561 su 1f44cfef (https://github.com/Gasss23/Gas/pull/561#issuecomment-8100282328): **APPROVATO CON RISERVE**. La MEDIA (base falsificabile) e una bassa erano già corrette qui; la terza (riavvii nel LEGGIMI) è corretta ora.

Secondo passaggio di sicurezza di M1, un agente nuovo per PR: tutti **APPROVATO CON RISERVE**, nessuna ALTA o MEDIA.
- #562 su 26f0c55a (https://github.com/Gasss23/Gas/pull/562#issuecomment-8119660142): quattro BASSE, da chiudere nella fetta 5 (file nascosti in «e altri N», testo che imita Gas, file mandato anche senza il messaggio, token cercato solo com'è).
- #561 su 1f44cfef (https://github.com/Gasss23/Gas/pull/561#issuecomment-8119668972): quattro BASSE. La prima diventa MEDIA se il token di Claude della gabbia non si può revocare: è il primo controllo dell'operatore prima di crearlo.
- #560 su 45f260da (https://github.com/Gasss23/Gas/pull/560#issuecomment-8119724444): tre BASSE e tre COSMETICHE, una già corretta nella #561, le altre in una fetta a parte sulla sonda.

Giri su 7879f1da, il codice di oggi: bot (https://github.com/Gasss23/Gas/pull/562#pullrequestreview-6521197010) e verifica esterna (https://github.com/Gasss23/Gas/pull/562#issuecomment-8120395509) **APPROVATO CON RISERVE**, nessuna ALTA o MEDIA. Corretta qui la bassa sul §0 dell'handoff; `/blocca!` con la punteggiatura attaccata è corretto nella #564.

Test:
- `tests/test_unit_gabbia_lavoro.py`: 194 passed, 1 skipped da root. Prima: 106 passed.
- `tests/test_unit_gabbia.py`: 143 passed, 2 skipped. `tests/test_unit_web_proxy.py`: 113 passed, 1 skipped.
- gabbia, gabbia_lavoro e web_proxy da utente senza privilegi: 452 passed, 2 skipped.
- telegram, voce, cancello, notte, sottofondo e claude_cli su 4373020a: 2299 passed. Su cb4246de telegram, sottofondo, claude_cli, cancello, voce, manutenzione e dotenv: 2560 passed.
- Kernel: 1453 PASS, 0 FAIL.
- Insieme largo sull'albero del primo riallineamento (gabbia, lavoro, proxy, cancello, telegram, voce, manutenzione, sottofondo, claude_cli): 3020 passed, 4 skipped.

## Anomalie

- Il ramo contiene per intero la #561, che da sola non si può mergiare: basta questa.
- Un test della gabbia è fallito una volta con due suite in parallelo («la gabbia è occupata»): la porta di prova l'aveva presa un'altra connessione. Ora i test usano porte che il sistema non dà alle connessioni in uscita.
- Telegram vero e macOS non provati da qui.

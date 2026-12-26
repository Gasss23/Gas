# Ultimo report — 2026-12-26 — comandi sul Mac, fetta 4: le modifiche fatte da Gas arrivano su Telegram (PR #562)

## DECISIONI UMANE RICHIESTE

1. Merge della PR #562, dopo #560 e #561 su cui è costruita (la #544 è su main dal 26-12) e subito dopo la #561. Fetta di sicurezza che tocca `scripts/`: `verifica-bot` sarà neutral, quindi decide l'operatore (CLAUDE.md §10), dopo il secondo passaggio di M1.
2. «Fermati» a voce (decisione 5): tocca `modules/voice/`, zona della chat Voce. M1 deve assegnarlo a quella chat o autorizzare questa.

## Esito

- **Modifiche all'operatore**: `FATTA`. Alla fine di un lavoro chiesto da Telegram arriva il messaggio e, come file allegato, le modifiche. Arrivano in privato e solo a chi ha chiesto il lavoro. La base del confronto e l'elenco dei file li dà Gas, non chi ha lavorato. Avvisi se ci sono caratteri invisibili, file che non si leggono o file nuovi esclusi da `.gitignore`. Dal terminale non esce niente.
- **Arresto**: `FATTA`. Finestra del Terminale chiusa e spegnimento valgono come `ferma`. Se il processo che seguiva il lavoro è morto, `ferma` uccide quello che girava ancora e lo dice. «/sblocca» vale solo scritto da solo.
- **Note basse** delle review #1108-G e #1111-G e della verifica esterna sulla #561: `FATTE`.
- **Riallineamento a main** (#544, #542, #555) attraverso #560 e #561: `FATTA`. Conflitti solo nei report e nella memoria del revisore.
- **Ultime note di #1121-G e #1122-G**: `FATTE`. `/coda` e «a che punto sei?» dicono anche se c'è un lavoro nella gabbia; le suite non vedono e non fermano un lavoro vero.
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
- #1126-G (note delle verifiche esterne): APPROVATO CON RISERVE, una bassa in un report, corretta, e una cosmetica.

Verifica esterna su 0a4f4f38 (https://github.com/Gasss23/Gas/pull/562#issuecomment-8086573718): **APPROVATO CON RISERVE**, due MEDIE. V-1: da dentro la gabbia si poteva falsificare la base del confronto e nascondere modifiche; ora la base la manda Gas. V-2: test instabile, CI rossa; la causa era nel codice (data del segno di arresto), corretta anche nella #561.

Secondo giro su bb6fe6db (https://github.com/Gasss23/Gas/pull/562#issuecomment-8087536672): **APPROVATO CON RISERVE**, una MEDIA: una cartella che la raccolta non riesce ad aprire faceva sparire modifiche senza dirlo; ora Gas lo dice. 

Terzo giro su c93a274a (https://github.com/Gasss23/Gas/pull/562#issuecomment-8100194906): **APPROVATO CON RISERVE**, nessuna ALTA o MEDIA. Due basse, corrette: un avviso innocuo di git faceva perdere tutto il lavoro (ora si raccoglie quello che si legge e Gas dice «da controllare»); le modifiche andavano a tutti gli ID Telegram ammessi (ora solo a chi le ha chieste, in privato). Due cosmetiche, corrette.

Verifica esterna sulla #561 su 1f44cfef (https://github.com/Gasss23/Gas/pull/561#issuecomment-8100282328): **APPROVATO CON RISERVE**. La MEDIA (base falsificabile) e una bassa erano già corrette qui; la terza (riavvii nel LEGGIMI) è corretta ora.

Il codice dopo queste correzioni non ha ancora una verifica esterna sua: si rifà quando la PR esce dalla bozza.

Test:
- `tests/test_unit_gabbia_lavoro.py`: 191 passed, 1 skipped, da root e da utente normale. Prima: 106 passed.
- `tests/test_unit_gabbia.py`: 142 passed, 2 skipped. `tests/test_unit_web_proxy.py`: 113 passed, 1 skipped.
- gabbia, gabbia_lavoro e web_proxy da utente senza privilegi: 448 passed, 2 skipped.
- telegram, voce, cancello, notte, sottofondo e claude_cli dopo le ultime correzioni: 2299 passed.
- Kernel: 1453 PASS, 0 FAIL.
- Insieme largo sull'albero riallineato (gabbia, lavoro, proxy, cancello, telegram, voce, manutenzione, sottofondo, claude_cli): 3020 passed, 4 skipped.

## Anomalie

- La PR è l'ultima di una catena (#560, #561): resta in bozza e senza etichetta `verifica` finché le altre due non sono mergiate.
- Un test della gabbia è fallito una volta con due suite in parallelo («la gabbia è occupata»): la porta di prova l'aveva presa un'altra connessione. Ora i test usano porte che il sistema non dà alle connessioni in uscita.
- Telegram vero e macOS non provati da qui.

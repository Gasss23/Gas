# Ultimo report — 2026-12-26 — comandi sul Mac, fetta 3: Gas lavora sul proprio codice nella gabbia (PR #561)

## DECISIONI UMANE RICHIESTE

1. Merge della PR #561, dopo la #560 su cui è costruita (la #544 è su main dal 26-12), e con la #562 subito dopo. Fetta di sicurezza che tocca `scripts/` e `.github/`: `verifica-bot` sarà neutral, quindi decide l'operatore (CLAUDE.md §10), dopo il secondo passaggio di M1.
2. Tetto di un lavoro. Il conto usa il tetto di oggi del cervello forte (`GAS_CLAUDE_CLI_TETTO_USD`, 5,75 $ equivalenti se non impostato). Un lavoro medio ne usa circa 2,3 (stima del revisore: 60 richieste con 60.000 token riletti ciascuna): in un giorno ce ne stanno due, poi il forte si ferma anche per la chat fino al giorno dopo. Raccomandazione: alzarlo quando si accende la gabbia, partendo dal 20% settimanale della decisione 4 calcolato sull'uso vero.
3. Il token di Claude per la gabbia lo crea l'operatore (passi in `scripts/gabbia/LEGGIMI.md`). Prima va guardato nelle impostazioni dell'account come si revoca un singolo token: la documentazione ufficiale non lo dice.

## Esito

- **Lavoro nella gabbia** (decisione 9, strada B): `FATTA`. `/lavora <compito>` da Telegram, o `python3 gas.py lavora` dal terminale: Gas fa una copia del proprio codice, ci lancia dentro `claude -p` come utente separato e alla fine salva le modifiche sul Mac con la loro impronta. Il codice vero non cambia e niente esce dal Mac.
- **Arresto** (decisione 5): `FATTA`. `/ferma` ferma il lavoro e tiene le modifiche; `/blocca` uccide subito tutto e non fa ripartire niente fino a `/sblocca`. Gli stessi dal terminale: `python3 gas.py ferma`, `blocca`, `sblocca`; Ctrl-C su un lavoro lanciato da lì vale come `ferma`. «Fermati» a voce: `DEFERITA — fetta 4`.
- **Tetti** (decisione 4): `FATTA`. Arresto dopo un'ora senza output; conto dei token letto mentre il lavoro va avanti, sommato a quello del cervello forte.
- **Token dedicato**: `FATTA`. Passa dall'ingresso del comando, mai dagli argomenti; coperto nella risposta e nel diario; modifiche che lo contengono scartate.
- **Riserve basse della #1105-G sulla sonda** (#560): `FATTE`.
- **Verifica esterna** (https://github.com/Gasss23/Gas/pull/561#issuecomment-8085286939): **BOCCIATO** su c026c037, corretta. V-1 ALTA: CI rossa per un test che passava solo da root. V-2 MEDIA: `gas.py ferma` non esisteva. V-3..V-6, basse e cosmetiche: lavoro perso con Ctrl-C, cartelle del bot e del lavoro, file esclusi da `.gitignore`, pezzo di token negli errori.
- **Verifica esterna, secondo giro** su 076748e4 (https://github.com/Gasss23/Gas/pull/561#issuecomment-8085836405): **APPROVATO CON RISERVE**. V-1 MEDIA solo nell'handoff (il verdetto #1106-G era sostituito da una copia del #1107-G), corretta. Restano per la fetta 4: V-2 BASSA (se muore il processo che segue il lavoro, `ferma` non lo vede più) e V-6 COSMETICA («/sblocca non ancora» sblocca).
- **Riallineamento a main** (#544, #542, #555) attraverso la #560: `FATTA`. Conflitti solo nei report e nella memoria del revisore.
- **Note del bot e della verifica esterna sulla #560** (nessuna ALTA o MEDIA): `FATTE`. Il proxy della gabbia tiene la porta anche su `::1`, il log dei rifiuti del browser torna come prima, due test in più.
- **Invio delle modifiche all'operatore**: `DEFERITA — fetta 4, PR #562`. **Token di Gas e PR aperta da Gas**: `DEFERITA — fetta 5`.

Review:
- #1103-G: BOCCIATO, quattro MEDIE. Il motore è stato riscritto.
- #1106-G: APPROVATO CON RISERVE. Una MEDIA (il conto segnava da 4 a 7 volte il costo vero, perché usava il prezzo prudente di riserva) e sei basse, corrette prima del commit. Il listino nuovo è quello ufficiale, controllato anche con il programma `claude` vero.
- #1107-G: APPROVATO CON RISERVE. Una bassa e due cosmetiche, corrette prima del commit.
- #1108-G: APPROVATO CON RISERVE. Una cosmetica (testi), per la fetta 4.
- #1110-G (test della CI): APPROVATO. #1111-G (punti della verifica esterna): APPROVATO CON RISERVE, due basse e una cosmetica, per la fetta 4. #1115-G (data del segno di arresto): APPROVATO.
- #1121-G (riallineamento): APPROVATO CON RISERVE, tre basse: due corrette nello stato, una resta («a che punto sei?» durante un lavoro nella gabbia). #1122-G (note sulla #560): APPROVATO CON RISERVE, una bassa (prova da fare sul Mac) e una cosmetica, per la fetta 4.

Test:
- `tests/test_unit_gabbia_lavoro.py` (nuovo): 106 passed, da root e da utente normale. Veri: git, copia, proxy, processi. Finti: `sudo`, Seatbelt e `claude`.
- `tests/test_unit_gabbia.py`: 142 passed, 2 skipped.
- `tests/test_unit_web_proxy.py`: 112 passed, 1 skipped (`::1` manca in questo container; il caso gira in CI).
- gabbia, gabbia_lavoro e web_proxy da utente senza privilegi: 361 passed, 2 skipped.
- Insieme largo: 2939 passed, 2 skipped. Kernel: 1453 PASS, 0 FAIL.
- 94 mutanti miei sul codice nuovo: 93 uccisi, vivo solo `--no-ext-diff` (equivalente); altri del revisore nei verdetti.
- Giro intero col programma `claude` vero e un token finto: arriva al servizio attraverso il proxy, riceve «token non valido» e non lascia niente in giro.

## Anomalie

- La CI della #562, che contiene questo codice, ha trovato un difetto raro: un `/ferma` mandato nello stesso istante di `/lavora` poteva andare perso, perché la data del segno la metteva il file system. Corretto qui.
- V-1 MEDIA della verifica esterna sulla #562, sulla raccolta delle modifiche di questa fetta: la base del confronto si poteva falsificare. Corretta nella #562.
- La CI è rimasta rossa su due push: provavo i test solo da root, e un test falliva solo da utente normale. Ora li lancio in tutti e due i modi.
- La PR è costruita sopra la #560: finché quella non è mergiata resta in bozza e senza etichetta `verifica`.
- Seconda MEDIA della verifica esterna sulla #562 che vale anche qui: una cartella che non si apre fa sparire modifiche in silenzio. Corretta nella #562, che va mergiata subito dopo.
- Il comportamento su macOS (Seatbelt, `sudo`, il git di Apple dentro il profilo) non si può provare da qui.

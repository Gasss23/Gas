# Ultimo report — 2026-12-29 — comandi sul Mac, fetta 6: sonda e note basse, con dentro le fette 3, 4 e 5 (PR #567)

## DECISIONI UMANE RICHIESTE

1. Merge della PR #567 (https://github.com/Gasss23/Gas/pull/567): **basta questo**. Il ramo contiene per intero #561, #562 e #564 ed è allineato a main (con #568 e #569): GitHub segna mergiate anche quelle. La #564 da sola ora ha conflitti con main e non va riallineata. È una fetta di sicurezza e tocca `scripts/` e `.github/`: `verifica-bot` sarà neutral, quindi il merge lo decide l'operatore (CLAUDE.md §10). Prima servono, su questa testa: CI, bot e verifica esterna; il controllo di M1 che la sua MEDIA sulla #564 (S-1, https://github.com/Gasss23/Gas/pull/564#issuecomment-8165894581) è chiusa; la prova della sonda sul Mac («Da fare sul Mac» nello stato), che non installa niente e non tocca `~/Gas`.
2. PR a parte sulla macchina di controllo, da assegnare (M1): `python3 -I -c` al posto di `python3 -c` in `.claude/hooks/promemoria_end.sh` e `.claude/hooks/review_gate.sh`. Oggi un ramo con una cartella `json/` nella radice fa girare il suo codice al primo hook. Raccomandazione: sì, prima di riprendere PR di altri.
3. Account GitHub di Gas, solo se si vuole usare `/proponi`: secondo account, fork e token classico col solo `public_repo` (passi in `scripts/gabbia/LEGGIMI.md`). Senza, il resto funziona e il comando non viene proposto.
4. Regola di merge per il codice di Gas (§8 della proposta): quando un agente riprende una PR di Gas, il merge resta all'operatore anche col verdetto pulito. Raccomandazione: sì.
5. PR aperte da Gas da solo, di notte: non costruite, scelta a parte dopo le prime PR chieste a mano.

## Esito

- **Bot (https://github.com/Gasss23/Gas/pull/567#pullrequestreview-6538522605) e verifica esterna (https://github.com/Gasss23/Gas/pull/567#issuecomment-8170422405) su 76fd40d6: APPROVATO CON RISERVE**, nessuna ALTA o MEDIA: `CHIUSE` in 663bf546.
  - Bot V-1 e verifica esterna V-2, BASSE: `/proponi_…` prepara la PR in un processo a parte e l'esito arriva in privato; prima il bot Telegram non leggeva altri messaggi, `/blocca` compreso.
  - Verifica esterna V-1 BASSA: un pacchetto in una cartella di `scripts/`, che prenderebbe il posto di uno script di controllo, non si propone.
  - Verifica esterna V-3 e V-4 e bot V-2, COSMETICHE: disco pieno alla copia di prova, caratteri ad uso privato, un nome pubblico e una riga lunga.
- **Secondo passaggio di M1 sulla #567 su 9dd6ff71, APPROVATO CON RISERVE** (https://github.com/Gasss23/Gas/pull/567#issuecomment-8169162289), solo note basse: `CHIUSE` in c8d957a6. S-1 BASSA: la sonda prova anche `::1`. S-2 BASSA: conta come diniego solo l'uscita di `curl` per «non connesso», con un controllo positivo, e il messaggio dice cosa è successo. S-3 COSMETICA: solo gli errori del computer danno «non provata».
- **Secondo passaggio di M1 sulla #564 su b95d5827** (https://github.com/Gasss23/Gas/pull/564#issuecomment-8165894581), una MEDIA che bloccava il merge: corretta in 79284f04, che è in questo ramo. **M1 deve ancora confermarlo su questa testa**.
- **La sonda prova di più** (secondo passaggio di M1 sulla #560, https://github.com/Gasss23/Gas/pull/560#issuecomment-8119724444): `FATTA`. S-2: socket Unix nella copia, indirizzo IP, altra porta e un altro nome nel tunnel di un sito permesso. S-3: con la porta occupata il doctor dice come sapere chi la tiene. S-4: limite scritto in `modules/web/proxy.py`. S-6: i file scritti fuori da una gabbia bucata, che solo l'amministratore può togliere, vengono nominati.
- **S-5 di M1 sulla #560** (cartella madre che è un collegamento, COSMETICA): `DEFERITA — cambia scripts/gabbia/lancia.sh, quindi chiede di reinstallare la gabbia con la password dell'operatore; al prossimo cambio di quel file`.
- **Bot sulla #564 su 528b5656, APPROVATO CON RISERVE** (https://github.com/Gasss23/Gas/pull/564#pullrequestreview-6537683151): `CHIUSE`. V-1 BASSA: i file sciolti in `scripts/`, la catena di controllo, non si propongono. V-2 BASSA (anche R-1137G-1): i report con regole e decisioni sono fra i file da guardare. V-3 COSMETICA: al posto di un comando che sarebbe rifiutato Gas dice il perché.
- **Verifica esterna sulla #564 su 528b5656, APPROVATO CON RISERVE** (https://github.com/Gasss23/Gas/pull/564#issuecomment-8167847611), nessuna ALTA o MEDIA: `CHIUSE`. V-1 BASSA: altri caratteri che non si vedono, tabulazioni in mezzo alle righe, fine riga mescolati. V-2 BASSA e V-4 COSMETICA: come V-1, V-2 e V-3 del bot. V-3 COSMETICA: un `/proponi` scritto a metà riceve l'uso. V-5 COSMETICA: commento sul tetto, misura giusta.
- **Bot sulla #562 su 25a12345** (https://github.com/Gasss23/Gas/pull/562#pullrequestreview-6536709760): `CHIUSE`. V-1 BASSA: `ferma` su un lavoro rimasto senza chi lo segue prende il turno della gabbia prima di uccidere; con un doctor in corso non uccide e lo dice. V-2 COSMETICA: la docstring di `tests/conftest.py` dice cosa isola davvero.

Review:
- #1138-G (prima versione): APPROVATO CON RISERVE, una bassa e una cosmetica, corrette prima del commit.
- #1139-G (versione committata): APPROVATO CON RISERVE, una cosmetica (un commento), corretta.
- #1140-G (il commento): APPROVATO.
- #1141-G (secondo passaggio di M1, prima versione): APPROVATO CON RISERVE, due cosmetiche, corrette prima del commit.
- #1142-G (versione committata): APPROVATO.
- #1143-G (note di bot e verifica esterna, prima versione): APPROVATO CON RISERVE, una bassa e una cosmetica, corrette prima del commit.
- #1144-G (versione committata): APPROVATO.

Test:
- Gabbia: 175 passed, 3 skipped. Lavori: 317 passed, 1 skipped. Proposta: 150 passed.
- Insieme largo: 3674 passed, 5 skipped. Da utente senza privilegi: 644 passed, 2 skipped. Kernel: 1453 PASS, 0 FAIL.

## Anomalie

- main è avanzato con la #568 e la #564 è andata in conflitto: invece di riallineare due PR si porta al verde solo questa, che la contiene. Con la #569 è andata in conflitto anche questa: ogni merge di report su main la ferma e fa rifare CI, bot e verifica esterna.
- macOS, GitHub vero e Telegram vero non provati da qui.

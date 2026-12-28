# Ultimo report — 2026-12-28 — comandi sul Mac, fetta 6: sonda e note basse (PR #567, in bozza)

## DECISIONI UMANE RICHIESTE

1. Merge della PR #567 (https://github.com/Gasss23/Gas/pull/567): **non ancora**. È in bozza e costruita sopra la #564: prima si mergia la #564, poi questa si riallinea a main ed esce dalla bozza. È una fetta di sicurezza: servono bot, verifica esterna e secondo passaggio di M1, e il merge lo decide l'operatore (tocca `scripts/`: `verifica-bot` neutral).
2. PR a parte sulla macchina di controllo, da assegnare (M1): `python3 -I -c` al posto di `python3 -c` in `.claude/hooks/promemoria_end.sh` e `.claude/hooks/review_gate.sh`. Oggi un ramo con una cartella `json/` nella radice fa girare il suo codice al primo hook. Raccomandazione: sì, prima di riprendere PR di altri.

## Esito

- **La sonda prova di più** (secondo passaggio di M1 sulla #560, https://github.com/Gasss23/Gas/pull/560#issuecomment-8119724444): `FATTA`. S-2: socket Unix nella copia, indirizzo IP, altra porta e un altro nome nel tunnel di un sito permesso. S-3: con la porta occupata il doctor dice come sapere chi la tiene. S-4: limite scritto in `modules/web/proxy.py`. S-6: i file scritti fuori da una gabbia bucata, che solo l'amministratore può togliere, vengono nominati.
- **S-5 di M1 sulla #560** (cartella madre che è un collegamento, COSMETICA): `DEFERITA — cambia scripts/gabbia/lancia.sh, quindi chiede di reinstallare la gabbia con la password dell'operatore; al prossimo cambio di quel file`.
- **Bot sulla #564 su 528b5656, APPROVATO CON RISERVE** (https://github.com/Gasss23/Gas/pull/564#pullrequestreview-6537683151): `CHIUSE`. V-1 BASSA: i file sciolti in `scripts/`, la catena di controllo, non si propongono. V-2 BASSA (anche R-1137G-1): i report con regole e decisioni sono fra i file da guardare. V-3 COSMETICA: al posto di un comando che sarebbe rifiutato Gas dice il perché.
- **Verifica esterna sulla #564 su 528b5656, APPROVATO CON RISERVE** (https://github.com/Gasss23/Gas/pull/564#issuecomment-8167847611), nessuna ALTA o MEDIA: `CHIUSE`. V-1 BASSA: altri caratteri che non si vedono, tabulazioni in mezzo alle righe, fine riga mescolati. V-2 BASSA e V-4 COSMETICA: come V-1, V-2 e V-3 del bot. V-3 COSMETICA: un `/proponi` scritto a metà riceve l'uso. V-5 COSMETICA: commento sul tetto, misura giusta.
- **Bot sulla #562 su 25a12345** (https://github.com/Gasss23/Gas/pull/562#pullrequestreview-6536709760): `CHIUSE`. V-1 BASSA: `ferma` su un lavoro rimasto senza chi lo segue prende il turno della gabbia prima di uccidere; con un doctor in corso non uccide e lo dice. V-2 COSMETICA: la docstring di `tests/conftest.py` dice cosa isola davvero.

Review:
- #1138-G (prima versione): APPROVATO CON RISERVE, una bassa e una cosmetica, corrette prima del commit.
- #1139-G (versione committata): APPROVATO CON RISERVE, una cosmetica (un commento), corretta.
- #1140-G (il commento): APPROVATO.

Test:
- Gabbia: 158 passed, 2 skipped. Lavori: 312 passed, 1 skipped. Proposta: 140 passed.
- Insieme largo: 3642 passed, 4 skipped. Da utente senza privilegi: 612 passed, 1 skipped. Kernel: 1453 PASS, 0 FAIL.

## Anomalie

- La #564 aspetta il nuovo secondo passaggio di M1 su 528b5656: per non spostarne la testa, le note basse uscite dopo sono chiuse qui.
- macOS, GitHub vero e Telegram vero non provati da qui.

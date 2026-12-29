# Ultimo report — 2026-12-29 — comandi sul Mac: note basse della #570 (PR #572)

## DECISIONI UMANE RICHIESTE

1. Merge della PR #572 (https://github.com/Gasss23/Gas/pull/572): dopo CI, bot, verifica esterna e secondo passaggio di M1. È una fetta di sicurezza e tocca `scripts/` (solo il LEGGIMI). Non è urgente: serve prima del primo lavoro vero nella gabbia.
2. **Prova di revoca del token di Claude**, prima del primo lavoro vero (passi in `scripts/gabbia/LEGGIMI.md`): se un token non si può revocare, il rischio che esca dalla gabbia diventa MEDIA e ci si ferma.
3. Regola di merge per il codice di Gas (§8 della proposta): il merge resta all'operatore anche col verdetto pulito. Raccomandazione: sì.
4. Account GitHub di Gas, solo se si vuole usare `/proponi_…` (passi in `scripts/gabbia/LEGGIMI.md`).

## Esito

Tutto nel commit ba399e67. Fonti: secondo passaggio di M1 su 75211eb3 (https://github.com/Gasss23/Gas/pull/570#issuecomment-8174030173), bot su ea49c61e (https://github.com/Gasss23/Gas/pull/570#pullrequestreview-6540103781), verifica esterna su 75211eb3 (https://github.com/Gasss23/Gas/pull/570#issuecomment-8174318732) e su ea49c61e (https://github.com/Gasss23/Gas/pull/570#issuecomment-8174968179), review #1149-G.

- **S-1 BASSA di M1** (V-3 BASSA della verifica esterna su ea49c61e): `CHIUSA`. Con `/blocca` e `/sblocca` a modifiche già raccolte, diff e scheda si tolgono e l'esito è «bloccato».
- **R-1149G-1 BASSA**: `CHIUSA`. Se il kill di `/blocca` colpisce la pulizia della copia, si pulisce una seconda volta; solo dopo `/blocca`.
- **V-1 BASSA del bot** (V-2 BASSA delle due verifiche esterne): `CHIUSA`. Il test aspetta il filo preciso, non il numero dei fili.
- **S-2 COSMETICA di M1** (V-4 del bot, V-5 della verifica esterna su ea49c61e): `CHIUSA`. `incompleto` dev'essere vero o falso; una scheda di prima della #570 è rifiutata.
- **S-3 COSMETICA di M1**: `CHIUSA`. `/blocca` dice se non ha potuto segnare il lavoro in corso.
- **S-4 COSMETICA di M1**: `CHIUSA`. `/sblocca` riporta a adesso i segni con la data nel futuro, se non c'è un lavoro in chiusura.
- **Cosmetiche**: `CHIUSE`. Diario di una copia rimasta (V-3 del bot, V-5 e V-4 delle verifiche esterne), docstring di `proposta.py` (V-2 del bot), riga del log per l'uscita 1 e testo della PR sui file esclusi (V-3 e V-4 della verifica esterna su 75211eb3), LEGGIMI (R-1149G-2).
- **`stato_progetto.md`, `stato_storico.md`, `bacheca.md` e `roadmap.md`** partono da quelli della #571 (6650a894), ancora aperta, per ridurre i conflitti fra le due. Quella che si mergia per seconda va riallineata nei report.

Review:
- #1149-G: APPROVATO CON RISERVE.
- #1153-G: APPROVATO CON RISERVE.
- #1154-G: APPROVATO.

Test:
- Lavori: 332 passed, 1 skipped. Proposta: 163 passed. Gabbia: 175 passed, 3 skipped.
- Insieme largo: 3778 passed, 5 skipped. Da utente senza privilegi: 672 passed, 2 skipped. Kernel: 1471 PASS, 0 FAIL. Tutti e tre sull'albero di ba399e67.
- Mutanti: 16 sulla prima versione e 19 sulle righe cambiate dopo, tutti uccisi alla fine; uno era vivo al primo giro e ha chiesto un test in più.

## Anomalie

- macOS (tempi veri dell'arresto), GitHub vero e Telegram vero non provati da qui.

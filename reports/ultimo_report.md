# Ultimo report — 2026-12-29 — comandi sul Mac: note basse dopo la #567 (PR #570)

## DECISIONI UMANE RICHIESTE

1. Merge della PR #570 (https://github.com/Gasss23/Gas/pull/570): dopo CI, bot, verifica esterna e secondo passaggio di M1. È una fetta di sicurezza e tocca `scripts/` (solo il LEGGIMI). Non è urgente: serve prima del primo `/proponi_…`, che senza l'account GitHub di Gas non c'è.
2. **Prova di revoca del token di Claude**, prima del primo lavoro vero (passi in `scripts/gabbia/LEGGIMI.md`): se un token non si può revocare, il rischio che esca dalla gabbia diventa MEDIA e ci si ferma.
3. PR a parte sulla macchina di controllo, da assegnare (M1): `python3 -I -c` al posto di `python3 -c` nei due hook `promemoria_end.sh` e `review_gate.sh`. Raccomandazione: sì.
4. Regola di merge per il codice di Gas (§8 della proposta): il merge resta all'operatore anche col verdetto pulito. Raccomandazione: sì.
5. Account GitHub di Gas, solo se si vuole usare `/proponi_…` (passi in `scripts/gabbia/LEGGIMI.md`).

## Esito

- **#567 mergiata** (023dacfa, 29-12, da M1), con dentro #561, #562 e #564. M1 ha confermato chiuse le MEDIE e ha provato la sonda sul Mac: `(True, …)` in 2,8 secondi (https://github.com/Gasss23/Gas/pull/567#issuecomment-8173104259).
- **S-1 BASSA di M1** (https://github.com/Gasss23/Gas/pull/567#issuecomment-8173104259), V-1 BASSA del bot (https://github.com/Gasss23/Gas/pull/567#pullrequestreview-6539083913) e V-1 BASSA della verifica esterna (https://github.com/Gasss23/Gas/pull/567#issuecomment-8171889784): `CHIUSA` in 74960c3b. Un `/sblocca` mandato subito dopo `/blocca` faceva salvare le modifiche del lavoro.
- **S-2 BASSA di M1**: `CHIUSA` in 8d26083f. Da una raccolta incompleta Gas non offre né accetta la richiesta di una PR.
- **S-3 BASSA di M1**: `CHIUSA` in 8d26083f. Il numero dei file nuovi esclusi da `.gitignore` è anche nel testo della PR.
- **S-4 BASSA di M1** (file di test e requisiti proponibili): `NON CAMBIATA — limite dichiarato, i file sono segnati e il LEGGIMI vieta di lanciare i test sul Mac`.
- **Cosmetiche** di bot e verifica esterna: `CHIUSE` in 74960c3b. Una copia senza diario non è un lavoro interrotto; un processo morto senza avvisare lascia una riga nel log.
- **Stato snellito**: le voci di #561, #562, #564 e #567 sono in `reports/stato_storico.md`; nello stato resta una riga con quello che è aperto.

Review:
- #1145-G: APPROVATO CON RISERVE.
- #1146-G: APPROVATO.
- #1147-G: APPROVATO CON RISERVE.
- #1148-G: APPROVATO.

Test:
- Lavori: 323 passed, 1 skipped. Proposta: 158 passed. Gabbia: 175 passed, 3 skipped.
- Insieme largo: 3682 passed, 5 skipped. Da utente senza privilegi: 652 passed, 2 skipped. Kernel: 1453 PASS, 0 FAIL.

## Anomalie

- La review #1145-G ha trovato instabile uno dei test nuovi (3 cadute su 40): corretto prima del commit, 0 su 60.
- macOS, GitHub vero e Telegram vero non provati da qui.

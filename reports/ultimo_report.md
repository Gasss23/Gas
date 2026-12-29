# Ultimo report — 2026-12-29 — comandi sul Mac: note basse dopo la #567 (PR #570)

## DECISIONI UMANE RICHIESTE

1. Merge della PR #570 (https://github.com/Gasss23/Gas/pull/570): lo fa M1. Il secondo passaggio c'è già su 75211eb3 (https://github.com/Gasss23/Gas/pull/570#issuecomment-8174030173, APPROVATO CON RISERVE); M1 non lo rifà se la testa nuova aggiunge solo main e i report, ed è così (vedi «Esito»). Mancano CI, bot e verifica esterna sulla testa nuova.
2. **Prova di revoca del token di Claude**, prima del primo lavoro vero (passi in `scripts/gabbia/LEGGIMI.md`): se un token non si può revocare, il rischio che esca dalla gabbia diventa MEDIA e ci si ferma.
3. PR a parte sulla macchina di controllo (`python3 -I -c` nei due hook `promemoria_end.sh` e `review_gate.sh`): assegnata da M1 a questa sotto-chat, in preparazione.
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
- **Main riunito** (d8ea6063): #547 e #548. Conflitti solo nei report; il codice della fetta non cambia: `git diff` del codice rispetto a main ha la stessa impronta (`git patch-id`) prima e dopo, 7df5104e6b85e2a7 per moduli, test e script, ac3bf07e13a351cf per `gas.py`.
- **Giri su 75211eb3**, nessuna ALTA o MEDIA: bot neutral, APPROVATO CON RISERVE (https://github.com/Gasss23/Gas/pull/570#pullrequestreview-6539781157: V-1 BASSA, V-2 e V-3 COSMETICHE); secondo passaggio di M1 APPROVATO CON RISERVE (https://github.com/Gasss23/Gas/pull/570#issuecomment-8174030173: S-1 BASSA, S-2, S-3 e S-4 COSMETICHE). `DEFERITE` a una PR dopo, perché M1 mergia questa senza rifare il passaggio solo se il codice non cambia. La verifica esterna su 75211eb3 è APPROVATO CON RISERVE (https://github.com/Gasss23/Gas/pull/570#issuecomment-8174318732: V-1 BASSA, il conflitto con main, chiusa dal merge; V-2 BASSA e V-5 COSMETICA, uguali a V-1 e V-3 del bot; V-3 e V-4 COSMETICHE, `DEFERITE` alla stessa PR; V-6 COSMETICA, righe superate in «Da fare sul Mac», corretta nello stato).
- **Riserve finali di #547 e #548** nello stato: `FATTA`. Il bot aveva segnalato che non c'erano (https://github.com/Gasss23/Gas/pull/547#pullrequestreview-6539723354, https://github.com/Gasss23/Gas/pull/548#pullrequestreview-6539830246).

Review:
- #1145-G: APPROVATO CON RISERVE.
- #1146-G: APPROVATO.
- #1147-G: APPROVATO CON RISERVE.
- #1148-G: APPROVATO.
- #1150-G (merge di main): APPROVATO CON RISERVE.

Test, sull'albero unito a main:
- Kernel: 1471 PASS, 0 FAIL. Insieme largo: 3764 passed, 5 skipped. Gabbia, lavori e proposta da utente senza privilegi: 658 passed, 2 skipped.

## Anomalie

- La review #1145-G ha trovato instabile uno dei test nuovi (3 cadute su 40): corretto prima del commit, 0 su 60.
- macOS, GitHub vero e Telegram vero non provati da qui.

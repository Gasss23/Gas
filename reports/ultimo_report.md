# Ultimo report — 2026-12-27 — comandi sul Mac, fetta 5: Gas apre la pull request (PR #564)

## DECISIONI UMANE RICHIESTE

1. Merge della PR #564 (https://github.com/Gasss23/Gas/pull/564), dopo la #562 su cui è costruita. È una fetta di sicurezza e tocca `scripts/` e `.github/`: `verifica-bot` sarà neutral, quindi il merge lo decide l'operatore (CLAUDE.md §10), dopo il secondo passaggio di M1.
2. **Come mergiare la catena**: la #561 da sola non si può mergiare, il suo `verifica-bot` è rosso per due MEDIE corrette solo nella #562. La #562 contiene per intero #560 e #561, è allineata a main e ha i controlli a posto. Raccomandazione: mergiare solo la #562; GitHub segna mergiate anche le altre due.
3. Account GitHub di Gas: se si vuole usare `/proponi`, l'operatore crea un secondo account GitHub per Gas, il suo fork e un token classico col solo permesso `public_repo` (passi in `scripts/gabbia/LEGGIMI.md`). Senza, tutto il resto funziona e il comando non viene proposto.
4. Regola di merge per il codice di Gas (§8 della proposta, ancora da confermare): quando un agente riprende una PR di Gas, il merge resta all'operatore anche col verdetto pulito. Raccomandazione: sì.
5. PR aperte da Gas da solo, senza il comando dell'operatore (di notte, al massimo 10): non costruite. È una scelta a parte, da fare dopo le prime PR chieste a mano.

## Esito

- **Gas apre la PR** (decisione 6): `FATTA`. Quando arrivano le modifiche di un lavoro arriva anche un comando da toccare: Gas ne fa una pull request pubblica, uguale a quello che l'operatore ha letto. Gas ha un account GitHub suo, senza permessi sul repo: può proporre, non mergiare.
- **Rilievi bassi dei secondi passaggi di M1**, i quattro sulla #562 e S-1 (per la parte del codice), S-2 e S-3 sulla #561: `FATTE`. I file da guardare vengono per primi col motivo; quello che viene dalla gabbia è separato da quello che dice Gas; senza il messaggio il file non parte.
- **Verifica esterna sulla #562**: APPROVATO CON RISERVE, nessuna ALTA o MEDIA. La bassa sull'arresto è chiusa qui: `/blocca!` e simili fermano, `/ferma` con altro testo risponde che non ha fermato niente.
- **Cancello**: `FATTA`. Negato al modello anche il nome del token di Claude della gabbia.
- **«Fermati» a voce**: `DEFERITA — zona di un'altra chat, da assegnare`.
- **Rilievi bassi di M1 sulla sonda**: `DEFERITI — fetta a parte`.

Review: Commit 7ffe850f (fetta 5): review #1130-G. Commit 01abaa3d (riserve della #1130-G e tre punti di M1 sulla #561): review #1131-G.

Test:
- Suite nuova: `88 passed`. Lavori nella gabbia: `226 passed, 1 skipped`.
- Insieme largo: 3157 passed, 4 skipped. Da utente senza privilegi: 459 passed, 1 skipped. Kernel: 1453 PASS, 0 FAIL.

## Anomalie

- La #561 ha il controllo del bot rosso per due MEDIE corrette solo nella #562: da sola non si può mergiare. La #562 le contiene tutte e due.
- Un giro del kernel ha trovato che la prima versione apriva un filo in più nel bot Telegram, cosa vietata da un test (un messaggio alla volta). Tolto: `/proponi` risponde come gli altri comandi.
- GitHub vero, Telegram vero e macOS non provati da qui.

# Ultimo report — 2026-12-28 — comandi sul Mac, fetta 5: Gas apre la pull request (PR #564)

## DECISIONI UMANE RICHIESTE

1. Merge della PR #564 (https://github.com/Gasss23/Gas/pull/564): **basta questo**. Il ramo contiene per intero #561 e #562 ed è allineato a main; GitHub segna mergiate anche quelle. È una fetta di sicurezza e tocca `scripts/` e `.github/`: `verifica-bot` sarà neutral, quindi il merge lo decide l'operatore (CLAUDE.md §10), dopo il secondo passaggio di M1 su questa testa.
2. Perché uno solo: M1 il 28-12 ha chiesto i rilievi S-1 e S-2 chiusi prima del primo lavoro vero, e sono chiusi qui, non nella #562. La #561 da sola non si può mergiare (`verifica-bot` rosso per due MEDIE corrette nella #562). In alternativa si può mergiare prima la #562, già pronta; poi questa va riallineata e rifà CI e bot.
3. Account GitHub di Gas: se si vuole usare `/proponi`, l'operatore crea un secondo account GitHub per Gas, il suo fork e un token classico col solo permesso `public_repo` (passi in `scripts/gabbia/LEGGIMI.md`). Senza, tutto il resto funziona e il comando non viene proposto.
4. Regola di merge per il codice di Gas (§8 della proposta, ancora da confermare): quando un agente riprende una PR di Gas, il merge resta all'operatore anche col verdetto pulito. Raccomandazione: sì.
5. PR aperte da Gas da solo, senza il comando dell'operatore (di notte, al massimo 10): non costruite. È una scelta a parte, da fare dopo le prime PR chieste a mano.

## Esito

- **Gas apre la PR** (decisione 6): `FATTA`. Quando arrivano le modifiche di un lavoro arriva anche un comando da toccare: Gas ne fa una pull request pubblica, uguale a quello che l'operatore ha letto. Gas ha un account GitHub suo, senza permessi sul repo: può proporre, non mergiare.
- **Rilievi bassi dei secondi passaggi di M1**, i quattro sulla #562 e S-1 (per la parte del codice), S-2 e S-3 sulla #561: `FATTE`. I file da guardare vengono per primi col motivo; quello che viene dalla gabbia è separato da quello che dice Gas; senza il messaggio il file non parte.
- **Verifica esterna sulla #562**: APPROVATO CON RISERVE, nessuna ALTA o MEDIA. La bassa sull'arresto è chiusa qui: `/blocca!` e simili fermano, `/ferma` con altro testo risponde che non ha fermato niente.
- **Cancello**: `FATTA`. Negato al modello anche il nome del token di Claude della gabbia.
- **«Fermati» a voce**: `DEFERITA — zona di un'altra chat, da assegnare`.
- **Verifica esterna** su b0c50e7c (https://github.com/Gasss23/Gas/pull/564#issuecomment-8121799481): **APPROVATO CON RISERVE**, nessuna ALTA o MEDIA. Una BASSA (una chiave finta vicina alla riga cambiata faceva rifiutare la PR) e quattro COSMETICHE corrette, una dichiarata come limite.
- **Test instabile della voce** che ha fatto rossa la CI della #562: `FATTA`, solo il test.
- **Riallineamento a main** (#560, #559) attraverso la #562: `FATTA`.
- **Rilievi bassi di M1 sulla sonda**: `DEFERITI — fetta a parte`.

Review:
- #1130-G (la fetta): APPROVATO CON RISERVE, tre basse e due cosmetiche, corrette.
- #1131-G (riserve e tre punti di M1): APPROVATO CON RISERVE, una bassa e due cosmetiche, corrette.
- #1132-G (note della verifica esterna): APPROVATO CON RISERVE, due cosmetiche, corrette.
- #1134-G (riallineamento e ultime note): APPROVATO CON RISERVE, una cosmetica in un report, corretta.

Test:
- Suite nuova: 91 passed. Lavori nella gabbia: 233 passed, 1 skipped.
- Insieme largo: 3167 passed, 4 skipped. Da utente senza privilegi: 469 passed, 1 skipped. Kernel: 1453 PASS, 0 FAIL.

## Anomalie

- La #561 ha il controllo del bot rosso per due MEDIE corrette solo nella #562: da sola non si può mergiare. La #562 la contiene e le corregge.
- Un giro del kernel ha trovato che la prima versione apriva un filo in più nel bot Telegram, cosa vietata da un test (un messaggio alla volta). Tolto: `/proponi` risponde come gli altri comandi.
- GitHub vero, Telegram vero e macOS non provati da qui.

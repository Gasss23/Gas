# Ultimo report — 2026-11-30 — Mani alla voce: note cosmetiche dei revisori

Sotto-chat di M1, ramo `claude/mani-voce-cosmetiche`, sopra `claude/mani-voce-bloccate` (PR #420), poi #419 … #415. Notte del 29/11: lavoro «fantasma», niente merge, niente attivazione.

## DECISIONI UMANE RICHIESTE

1. Merge, in ordine: #415, #416, #417, #418, #419, #420, poi la PR di questo ramo.
1bis. **Verifica esterna e bot #419 V-1 (gravità media; bot BOCCIATO su 6daa889d), aperta e fuori da questa chat — via (a) di M1, la fa la sotto-chat del bot in una PR separata; dopo il merge si porta main in #419/#420 e si rilancia il bot:** `.claude/esecutore_richieste.md` va aggiunto a `MACCHINA_BOT` in `scripts/bot_esito.py` prima di attivare F5 (stanotte quel file era di un'altra sotto-chat). Piano §7. CI e bot sulle PR aperte: vedi handoff §6 (non tutte erano concluse alla scrittura). Verdetti dei bot con sole note basse; decide l'operatore.
2. **Prerequisito di F5 (R-896MV-1/2)**: Gas sul Mac (crea le issue, scrive i COMANDO) e l'esecutore cloud (scrive PRESA ed ESITO) devono avere due login GitHub diversi. Con lo stesso login il codice non mergia mai. Oggi probabilmente sono tutti e due l'account dell'operatore: serve un account o una GitHub App per uno dei due lati.
3. Attivazione di F5: i passi esatti sono nel piano §7 (`reports/mani_voce_piano.md`). Li esegue M1 dopo l'ok: add_repo, ambiente, prova a mano, scheduled task.

## Esito per fetta

- **F5 fantasma**: FATTA (dc93f942, ad289dcf). Contenuto:
  - `modules/sviluppo/esecutore.py`: regole dell'esecutore. Finestra 8-22 ora di Roma; tetto di 2 al giorno contato dai commenti PRESA; 30 minuti di attesa; COMANDO accettati solo dal login di Gas; merge solo se tutti i COMANDO dopo l'ultimo ESITO sono MERGIA. Prima del merge, §10 sulla PR viva: aperta verso main, clean, CI e bot a posto, testa uguale allo SHA scritto nell'ESITO.
  - `.claude/esecutore_richieste.md`: il prompt fisso dell'esecutore.
  - In `esiti.py`: `ESITO: mergiata` e la chiave `SHA:`.
  - 57 test nuovi, con il loro step in CI.
  - Revisore: #896-MV APPROVATO CON RISERVE, poi #897-MV APPROVATO.
- **Correzione del bot sulla #416, V-1** (ad289dcf): sul Mac anche il turno «mergia N» fa cadere la domanda di annullo in attesa. Revisore #898-MV APPROVATO.
- **Nota V-2 del bot sulla #415** (dc93f942): sul Mac «mergia N» viene rifiutato anche se manca kernel.root.
- **Note basse vecchie** (e1813f1e): FATTE.
  - R-881MV-1: con la pagina N>1 si rilegge anche la N-1, così un commento cancellato fra due letture non fa perdere un esito.
  - Le domande nello stato si tengono fino a 1000, le più recenti; il massimo vivo è 700.
  - «no N» / «mergia N» senza domanda: la risposta fissa suggerisce di riscrivere con altre parole.
  - Revisore #899-MV (APPROVATO CON RISERVE, R-899MV-1 bassa) → #900-MV APPROVATO.

- **Correzioni dei verificatori su #417 e #418** (469be83a, e3e5c322, aa4700aa):
  - una richiesta presa e mai finita compare in `bloccate` dopo 6 ore e riceve un ESITO «ferma» (bot #417 V-1); con due PRESA va avanti solo la prima; mai sulle annullate;
  - lo SHA si controlla con `fullmatch` (verifica esterna #417 V-1);
  - la potatura non tocca mai una domanda viva (bot #418 V-1);
  - `.claude/esecutore_richieste.md` entra nel perimetro di review (verifica esterna #418 V-2, gravità media);
  - i check contano solo se pubblicati dall'app giusta (verifica esterna #418 V-3).
  - Revisore #901-MV → #902-MV, #903-MV, #904-MV APPROVATO.

- **Verifica esterna #419, V-2 e V-4** (questo ramo): un try per ogni issue in `prese_bloccate`, l'avviso parte dal primo PRESA. Revisore #905-MV APPROVATO. V-3 dichiarata come limite nel piano.
- **Note cosmetiche** (#905-MV e #900-MV, questo ramo): variabile `prima_presa`, log della issue saltata, test del tetto legato a `_tetto_giorno()`. Revisore #906-MV APPROVATO.

## Anomalie

- La verifica esterna della #418 ha pubblicato per errore anche un verdetto vecchio (della #415): https://github.com/Gasss23/Gas/pull/418#issuecomment-7264830689, poi quello giusto (…7264834971). L'operatore può cancellare il primo.
- Nessuna scheduled task creata, nessun add_repo, nessuna credenziale chiesta.

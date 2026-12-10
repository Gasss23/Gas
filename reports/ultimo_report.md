# Ultimo report — 2026-12-10 — R9 «piccole»: errori dei provider dal testo o dagli attributi difettosi

## DECISIONI UMANE RICHIESTE

1. Merge della PR #454 (https://github.com/Gasss23/Gas/pull/454). Il verdetto del bot decide se M1 può mergiarla da solo (regola di merge di CLAUDE.md §10).

## Esito

Fetta unica: **R9 «piccole»**, la prossima voce della roadmap senza decisioni dell'operatore, chiesta da M1. Esito: **FATTA**.

- `rifletti`: un errore del provider con un `__str__` difettoso fermava la riflessione in «errore interno», senza provare il provider successivo (riserva della verifica esterna #157). Ora prosegue col successivo.
- `run_turn` (R-939R9-1, trovata dal revisore): lo stesso difetto faceva uscire l'eccezione dal turno, con un crash della CLI (§9) e «Errore interno» su Telegram, senza provare gli altri provider.
  - Testo e attributi dell'errore ora si leggono senza mai sollevare: `_testo_eccezione` e `_attributo_sicuro`.
  - Vale per il 400 di Gemini, il log, la classificazione, il costo del forte, `_motivo_forte` e la rete esterna di `rifletti` (R-939R9-2).
- R-202-2 e R-939R9-3: il messaggio del recap non fidato spiega come ripartire con `clear`, senza promettere troppo.
- R-204-1: test che `_TOOL_OUTPUT_FIDATO` e `UNTRUSTED_INPUT_TOOLS` siano disgiunti.
- Test nuovi:
  - T80R9a-g;
  - T115R9a-d, con round-trip §7: il primo provider fallisce, il secondo fa tool → risposta finale.
  - Suite del kernel: da 1225 (main 7c5b2700) a 1236 PASS, 0 FAIL.
- Roadmap R9 e stato aggiornati.

Revisore:
- #939-R9 APPROVATO CON RISERVE.
- #940-R9 APPROVATO CON RISERVE, con mutazioni fatte dal revisore.
- #941-R9 APPROVATO CON RISERVE.

Resta aperta solo R-941R9-1 (BASSA, test), tracciata nello stato.

## Anomalie

- Il primo test dichiarava «mai un'eccezione», ma `rifletti` non crashava già prima: la sua rete esterna chiudeva in «errore interno». Il difetto vero era la cascata interrotta. Ho corretto titoli e asserzioni prima del commit.

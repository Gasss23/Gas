# Ultimo report — 2026-12-10 — R9 «piccole»: errori dei provider dal testo o dagli attributi difettosi

## DECISIONI UMANE RICHIESTE

1. Merge della PR #454 (https://github.com/Gasss23/Gas/pull/454). Il verdetto del bot decide se M1 può mergiarla da solo (regola di merge di CLAUDE.md §10).

## Esito

Fetta unica: **R9 «piccole»**, la prossima voce della roadmap senza decisioni dell'operatore, chiesta da M1. Esito: **FATTA**.

- `rifletti`: un errore del provider con un `__str__` difettoso fermava la riflessione in «errore interno», senza provare il provider successivo (riserva della verifica esterna #157). Ora prosegue col successivo.
- `run_turn` (R-939R9-1, trovata dal revisore): lo stesso difetto faceva uscire l'eccezione dal turno, con un crash della CLI (§9) e «Errore interno» su Telegram, senza provare gli altri provider.
  - Testo e attributi dell'errore ora si leggono senza mai sollevare: `_testo_eccezione` e `_attributo_sicuro`.
  - Vale per il 400 di Gemini, il log, la classificazione, il costo del forte, `_motivo_forte` e la rete esterna di `rifletti` (R-939R9-2).
- Scope ridotto su richiesta di M1 (2bb9d386): R-202-2 (messaggio del recap), R-204-1 (test di disgiunzione) e la riga «Piccole» della roadmap sono della PR #453 dell'altra sotto-chat. Qui sono tornati come su main.
- Conflitto rimasto con la #453: solo la rete esterna di `rifletti`. La regola l'ha decisa M1 ed è in bacheca (6f272846): nel log `_anteprima_log(_testo_eccezione(e))` NON FIDATO, nell'esito solo il tipo.
- Test nuovi:
  - T80R9a, b, c, f, g e h;
  - T115R9a-i, con round-trip §7: il primo provider fallisce, il secondo fa tool → risposta finale. T115R9i copre il doctor.
  - Suite del kernel: da 1225 (main 7c5b2700) a 1240 PASS, 0 FAIL.
- Merge di main b522727c (10-12, su richiesta di M1), dopo il merge della #453. La rete esterna di `rifletti` segue la decisione di M1: nel log `_anteprima_log(_testo_eccezione(e))` marcato NON FIDATO, nell'esito solo il tipo. T80ah della #453 e T80R9g di questo ramo sono verdi. Kernel dopo il merge: 1302 PASS, 0 FAIL (review #947-R9-merge).
- Bot su 7cb14a47: APPROVATO CON RISERVE, 2 BASSE chiuse in un solo giro, come chiesto da M1.
  - V-1: il ping dei provider nel `doctor` ora usa `_codice_stato` e `_testo_eccezione`.
  - V-2: la descrizione della PR è aggiornata.
- Riserve BASSE chiuse su richiesta di M1:
  - R-941R9-1: il costo del forte viene registrato anche con un attributo difettoso;
  - V-1 della verifica esterna: nuovo `_codice_stato`, accetta `status_code` solo se è un int vero;
  - R-943R9-1.
- Roadmap R9 e stato aggiornati.

Revisore:
- #939-R9, #940-R9, #941-R9, #942-R9 e #943-R9: APPROVATO CON RISERVE.
- #944-R9 e #945-R9: APPROVATO.

Verifica esterna (su da8be0fc, prima della riduzione dello scope): APPROVATO CON RISERVE, solo BASSE.

Aperta, tracciata nello stato: solo V-3 COSMETICA (altri `str(e)` fuori scope).

## Anomalie

- Il primo test dichiarava «mai un'eccezione», ma `rifletti` non crashava già prima: la sua rete esterna chiudeva in «errore interno». Il difetto vero era la cascata interrotta. Ho corretto titoli e asserzioni prima del commit.

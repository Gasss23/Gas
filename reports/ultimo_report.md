# Ultimo report — 2026-12-29 — hook che non eseguono codice del ramo scaricato (PR #571)

## DECISIONI UMANE RICHIESTE

1. Merge della PR #571 (https://github.com/Gasss23/Gas/pull/571): dopo CI, bot, verifica esterna e secondo passaggio di M1. È la macchina di controllo: il bot può essere neutral e in quel caso decide l'operatore.
2. `.claude/commands/fine-task.md` (R-1151G-4 BASSA): aggiungere `-I` ai suoi quattro `python3 -c`? Decide M1. Raccomandazione: sì, nella prossima PR sulla macchina di controllo.

## Esito

- **Hook con Python isolato** (f14000d8): `FATTA`. `-I` in ogni `python3 -c` e `python -c` di `promemoria_end.sh` e `review_gate.sh`. Il difetto l'ha trovato il revisore nella #1136-G; la PR l'ha chiesta M1 il 29-12.
- **`scripts/hash_diff_staged.sh`**: `FATTA`, fuori dalla lettera della richiesta di M1. Lo lancia `review_gate.sh` e aveva lo stesso difetto, nel solo ripiego senza `sha256sum` e `shasum`.
- **Test**: moduli ostili veri nella radice, con e senza `jq`, con il solo `python`; un test rifiuta le chiamate future senza `-I`. In più, `LC_ALL=C` nella prima ricerca di `review_gate.sh`: un accento letto male non apre il gate (R-1151G-1).
- **Non cambiato**: i `python3 -c` che l'agente lancia a mano seguendo `.claude/commands/fine-task.md`. Non sono hook, e girano sul ramo dell'agente.
- **#570 mergiata** (b3ab3421, da M1): stato, storico, roadmap e bacheca aggiornati. La verifica esterna sulla sua testa è arrivata dopo il merge: APPROVATO CON RISERVE, nessuna ALTA o MEDIA (https://github.com/Gasss23/Gas/pull/570#issuecomment-8174968179). Le note basse sono corrette in un altro ramo, PR dopo.

Review:
- #1151-G: APPROVATO CON RISERVE.
- #1152-G: APPROVATO CON RISERVE.

Test:
- Suite degli hook: 222 passed.
- Handoff-check, bot e gasmerge: 1212 passed.
- Mutanti: tolto `-I` da ognuna delle cinque chiamate e `LC_ALL=C` dalla ricerca, tutti uccisi.

## Anomalie

Il Mac non è provato da qui: `python3` di Xcode, bash 3.2 e grep di sistema.

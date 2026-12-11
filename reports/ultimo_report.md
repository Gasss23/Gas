# Ultimo report — 2026-12-11 — Bot: falso rosso con «Nessun finding ALTA o MEDIA.»

## DECISIONI UMANE RICHIESTE

1. Merge della PR #469 (https://github.com/Gasss23/Gas/pull/469). Tocca la macchina del bot, quindi il check sarà neutral e il merge lo decide l'operatore.

## Esito

Fetta unica: **falso rosso del bot** (chiesta da M1 dopo la #464) — **FATTA**.

- Sulla #464 (fd716857) il bot ha dato un verdetto con sole BASSE e COSMETICHE, ma il check è uscito failure. La causa: la frase finale «Nessun finding ALTA o MEDIA.» veniva letta come gravità da `_gravita_nel_testo` (`scripts/bot_esito.py`). L'ho verificato chiamando la funzione.
- Correzione: `_RIGA_NESSUN_GRAVE` toglie solo la riga che è per intero quella frase. La regex è lineare.
- Restano bloccanti (nel dubbio blocca):
  - ogni aggiunta sulla riga;
  - la virgola;
  - «NESSUN» tutto maiuscolo;
  - un finding vero;
  - il campo strutturato;
  - bidi e invisibili.
- Test `TestNessunFindingGrave` (17 casi). Suite verifica_bot: 892 passed; gasmerge: 126 passed.
- Revisore:
  - #956-BOT APPROVATO CON RISERVE: regex quadratica senza punto finale e un test che non provava il testo libero, chiusi prima del commit;
  - #957-BOT APPROVATO.
- Notizia in bacheca e riga nello stato.

- Merge di main 4e741caf (#465) l'11-12: conflitto solo nella bacheca, tenute le due notizie (regola 3); stato di main più la riga del ramo. Nessun file del perimetro dal lato di main (CLAUDE.md e report), quindi niente revisore sul merge.

- Merge di main 9fa54d9e (#467) l'11-12: conflitti solo in memoria e log di sessione (regola 3). Review #964-BOT-merge: APPROVATO. Kernel sull'indice 1353 PASS, 0 FAIL; verifica_bot + gasmerge 1018 passed. Nello stato: #467 tra le mergiate e in «Da fare sul Mac», riserve del bot su 05e31774 nella voce #469 (V-1 BASSA in una fetta dopo, per decisione di M1).

## Anomalie

Nessuna.

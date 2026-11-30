# Ultimo report — 2026-11-30 — Bot di verifica: la macchina dei merge delle richieste in MACCHINA_BOT

Sotto-chat di M1 (session_01FgYcG4uNEqggobeJsbmE93), ramo `claude/bot-macchina-merge`, PR #428. Lavoro «fantasma» della notte del 29/11: niente merge.

## DECISIONI UMANE RICHIESTE

1. Merge di questa PR: tocca `scripts/bot_esito.py` (macchina del bot), check `verifica-bot` neutral, decide l'operatore (CLAUDE.md §10). È indipendente dalle due PR sul classificatore: righe diverse dello stesso file.
2. Da decidere (operatore): mettere anche il cancello delle firme `modules/gate/gate.py` in `MACCHINA_BOT`. Oggi i suoi test (`tests/test_unit_gate.py`) ci sono già, il codice no. Non l'ho aggiunto: porterebbe all'operatore ogni PR del cancello.

## Esito per fetta

- **C — macchina dei merge delle richieste in `MACCHINA_BOT`** (V-1 MEDIA della verifica esterna #419, via M1): FATTA. Entrano `.claude/esecutore_richieste.md`, tutto `modules/sviluppo/` (esecutore, esiti, cassetta, richieste, `__init__`), `modules/__init__.py` e i quattro file di test, con il motivo di ognuno. Un test controlla che ogni modulo caricato dal processo che decide il merge cada in `MACCHINA_BOT`. La regola vale anche per file non ancora su main (#417/#419), con maiuscole diverse e per i rename. Restano fuori, motivati: il cancello e il flusso delle firme (motore di Gas, non macchina dei merge). Revisore #909-MB BOCCIATO (mancavano i moduli caricati dall'esecutore: `richieste.py`, `__init__`) → #910-MB APPROVATO CON RISERVE (R-910MB-1/2/3) → #911-MB APPROVATO (il test guarda ogni file del repo caricato, non solo `modules/`).

## Anomalie

- Limite dichiarato (R-910MB-2): il test sugli import non vede gli import fatti dentro le funzioni. Il processo Telegram che scrive il COMANDO MERGIA dipende comunque da tutto il motore (cancello, bot): confine parziale, decisione dell'operatore.

- Effetto voluto: dopo il merge, le PR della chat mani-voce che toccano `modules/sviluppo/` avranno `verifica-bot` neutral (merge all'operatore), anche #417 e #419 se arrivano dopo.

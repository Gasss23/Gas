# Ultimo report — 2026-12-06 — Mani alla voce: note basse dopo il merge della #435

Sotto-chat di M1, ramo `claude/mani-voce-note-firma` da main c81f30f2 (#435 mergiata). Richiesta di M1: PR piccola con la V-1 del bot (regex), il commento vecchio in cassetta.py e `modules/__init__.py` al livello 3.

## DECISIONI UMANE RICHIESTE

1. Prima di accendere F5: regola «Restrict updates» su main (piano §7, passo 0).
2. Sul Mac: `python gas.py firma-chiavi`, poi la chiave pubblica a M1.
3. Merge di questa PR: tocca la macchina del bot, decide l'operatore.

## Esito per fetta

- **Comandi «mergia/no» più severi** (bot #435 V-1): FATTA (5f20111e). «no 3 volte», «no 5 minuti», «mergia 2 volte» non sono più comandi; il codice si accetta solo dopo «mergia» ed esattamente con l'alfabeto e la lunghezza giusti (alfabeto unico in `esiti.py`).
- **Commento «mergia N <sha7>»** in cassetta.py: FATTA (5f20111e).
- **`modules/__init__.py` al livello 3** (verifica esterna #435 V-2), anche la copia in `modules/__pycache__/` (R-939MV-1): FATTA (5f20111e).
- Revisore #939-MV APPROVATO CON RISERVE → #940-MV APPROVATO. Aperta R-939MV-2 bassa (esperienza d'uso: un codice scritto male va al modello come frase normale).
- Test: 7 suite collegate 2204 passed; voce 249 passed; kernel 1225 PASS, 0 FAIL.

- **Bot #445 V-1** (BOCCIATO: «no 412 aspetta» non era più un NO): FATTA (e177edf1). Per una PR con domanda o comando vivo la forma larga è un NO (o, per «mergia», una risposta fissa), mai il modello; «no 3 volte» senza PR viva resta frase normale; anche il server voce la riconosce. Revisore #941 → #942 → #943-MV APPROVATO. 7 suite 2212 passed.
- **Merge di main 94f01b80 (#443)**: FATTO (196d3bcc), solo documenti.

- **Merge di main 7c5b2700 (#439)**: FATTO (79b3554b), solo documenti.
- Bot e verifica esterna su f029595c: APPROVATO CON RISERVE, solo basse; CI verde.

## Anomalie

- Nessuna.

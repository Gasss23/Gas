# Ultimo report — latenza della voce, fetta 2 (suono «ho sentito»)

**Data:** 2026-12-22 · **Chat:** sotto-chat latenza voce di M1 · **Ramo:** `claude/voce-sentito`

## Cosa ho fatto

1. `clients/voice/ascolto.py`: appena finisce la richiesta, e prima dell'invio al server, l'ascolto del Mac suona in locale un suono breve. È il Pop di sistema, a metà volume, con afplay non bloccante fermato dopo 3 s. Il primo suono arriva in circa 0 s dalla fine della frase (bersaglio di M1: entro 1 s), senza server e senza cervello.
2. `GAS_ASCOLTO_SENTITO` decide il suono:
   - vuoto: Pop;
   - `0` o `no`: spento;
   - un nome di suono di sistema (Tink, Morse…) oppure un percorso assoluto.

   Un valore non valido o un file che manca spengono il suono e lo scrivono nel log.
3. Test: `tests/test_unit_voce_ascolto.py`, 430 passed, 12 nuovi.
4. Revisore: #1074-L e #1075-L APPROVATO CON RISERVE, sole BASSE. Sono in `reports/stato_progetto.md`.

## Da fare dopo il merge (li esegue M1 sul Mac)

1. `git pull` in `~/Gas`.
2. Riavvio dell'ascolto.
3. Prova a voce. Se il Pop dà fastidio: `GAS_ASCOLTO_SENTITO=0` nel `.env`, oppure un altro suono.

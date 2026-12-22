# Ultimo report — latenza della voce, fetta 1 (processo `claude -p` pronto)

**Data:** 2026-12-22 · **Chat:** sotto-chat latenza voce di M1 · **Ramo:** `claude/voce-latenza-pronto`

## Problema

L'operatore dice che Gas a voce ci mette «troppi troppi secondi». Misura dal Mac (`python3 -m modules.voice.tempi`): stt 630 ms, prima frase del cervello 3737 ms, cervello 4550 ms, prima frase della sintesi 1149 ms, primo audio 5683 ms. Bersaglio: primo suono entro 1 s dalla fine della frase e prima frase vera entro 2,5 s.

## Cosa ho fatto

1. **Misure nel cloud con la CLI vera** (Opus, stesso prompt):
   - avvio a freddo di `claude -p`: circa 0,3 s fino alla prima riga, e circa 0,7 s in tutto sul primo testo;
   - `--json-schema`: costa da 0,1 a 0,4 s sul primo testo. Resta, perché serve alle chiamate agli strumenti e all'anticipo;
   - con `-p` e stdin di testo la CLI aspetta l'ingresso solo 3 s («no stdin data received in 3s»). Con `--input-format stream-json` (opzione della cli-reference ufficiale) aspetta senza limite.
2. **`brains/claude_cli.py`**, solo a voce:
   - dopo una chiamata riuscita si avvia il processo per la chiamata successiva (`_ProcessoPronto`). Il processo aspetta una riga stream-json;
   - il system prompt di Gas va in testa all'ingresso, nel blocco `<sistema_gas_CODICE>`. Il motivo: cambia a ogni turno, per il pin della memoria e per l'ora nell'istruzione del turno;
   - il processo pronto si butta in quattro casi: se cambiano strumenti, modello o comando; dopo `GAS_CLAUDE_PRONTO_SEC` secondi (600 di default); all'uscita del programma; se la chiamata si rompe;
   - se il processo pronto muore senza risposta, si fa un solo tentativo a freddo;
   - `GAS_CLAUDE_PRONTO=0` spegne tutto: la voce torna com'era prima. Una CLI che rifiuta `--input-format` fa tornare da sola all'ingresso di testo. Il testo scritto (Telegram, terminale) non cambia.
3. **Risultato nel cloud**: primo testo da 1,9–2,2 s a 1,55–1,8 s; `fuori_cli` da 0,7–0,9 s a 0,2–0,3 s. Round-trip con una chiamata a strumento sul processo pronto: OK. Sul Mac l'avvio pesa di più (M1, 11 nov: 6,5–7,7 s contro 2,4–2,9 nel cloud), quindi lì il guadagno atteso è maggiore. Va misurato col log `tempi claude-cli`, campi `pronto=si` e `fuori_cli`.
4. **Test**: `tests/test_unit_claude_cli.py` 107 passed (30 nuovi, con un `claude` finto ma vero processo). Kernel `python tests/test_unit_kernel.py`: 1445 PASS, 0 FAIL. Suite della voce: 486 passed. Tutte le suite voce più dotenv e claude_cli: 802 passed.
5. **Revisore**: #1071-L e #1072-L APPROVATO CON RISERVE (3 riserve basse, tutte chiuse nel ramo); #1073-L APPROVATO; #1076-L e #1077-L APPROVATO sulle correzioni del bot.
6. **Bot su 4f7ec7d3**: APPROVATO CON RISERVE, sole basse e una cosmetica. Correzioni:
   - V-1: ora `GAS_CLAUDE_PRONTO=0` riporta la voce identica a prima;
   - V-3 e V-4: commenti corretti;
   - V-2: sonde d'iniezione sul modello vero, 12 su 12 resistite in tutte e due le disposizioni (`reports/sonde_iniezione_voce.md` e `.py`, si possono rilanciare);
   - secondo giro del bot: ripiego automatico se la CLI rifiuta `--input-format`.
7. **Bacheca**: una riga sui file toccati. `modules/voice/server.py` e `gas.py` restano fuori, perché sono della PR #542 della chat voce.

## Da fare dopo il merge (li esegue M1 sul Mac)

1. `git pull` in `~/Gas` e riavvio del server voce.
2. Qualche turno a voce, poi `grep "tempi claude-cli" gas_debug.log | tail` e `python3 -m modules.voice.tempi`.

## Prossime fette (proposte a M1)

- Fetta 2 (ramo `claude/voce-sentito`, in corso): suono locale «ho sentito» nel client dell'ascolto (`clients/voice/ascolto.py`), appena finisce la richiesta e senza server: primo suono in circa 0 s.
- Sintesi: è già sul modello più rapido (`eleven_flash_v2_5`) con connessione tenuta aperta. Il guadagno vero sarebbe lo streaming dell'audio della prima frase, o una prima frase più corta: tocca `modules/voice/server.py` (PR #542 aperta), quindi va fatto dopo il suo merge.

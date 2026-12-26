# Ultimo report — 2026-12-21 — V1 fetta 1: dalla conversazione a voce al compito in coda (PR #542)

## DECISIONI UMANE RICHIESTE

1. Decisione di M1 per delega (22-12), che l'operatore può bocciare: un «sì» nel seguito subito dopo un «Vado?» detto a voce avvierà il compito anche senza «Hey Jarvis» (solo piani V1, azioni gravi alla firma Telegram, via che scade alla chiusura del seguito). Da costruire in una fetta dopo la #542.
2. Merge della PR #542 secondo CLAUDE.md §10 (tocca il kernel e il server voce, e il consenso al via).
3. Dopo il merge, sul Mac: `git pull` in `~/Gas`, riavvio del server voce e del bot Telegram.

Decisione presa (M1 su delega dell'operatore, 21-12): a voce anche i compiti a orario passano dal «Vado?» (già così nel codice).

## Esito

- **Conversazione guidata a voce (domande → piano breve → «Vado?»)**: `FATTA` — istruzione `_PROGETTO_VOCE` nel turno parlato.
- **Solo un sì vero dell'operatore avvia il compito**: `FATTA` — in gas.py `e_si_al_via` e `chiede_il_via`; a voce, senza firma, `in_sottofondo` senza via risponde `VIA_VOCE_MANCANTE`; il via vale per un solo compito; cancello e firme invariati (con finestra contaminata si va ancora alla firma); «Vado?» contato solo nella parte detta (R-1047S-1, ec45ac28).
- **«A che punto sei?»**: `FATTA` — risposta dal codice (passi fatti, percentuale, coda, ultimo finito; mai il testo dei passi); `/coda` mostra i passi.
- **Avviso a fine lavoro**: `C'ERA GIÀ` — Telegram subito, a voce alla prossima attivazione.
- **Sì nel seguito**: risposta fissa, nessun avvio (vedi decisione 1).
- **Riga «Priorità dell'operatore V1-V5» nello stato (bot #540 V-2)**: `FATTA`.
- **Bot #542 su 1d047e8d, V-1 MEDIA (piano cambiato nel seguito perso)**: `NON RIPRODOTTA` nella forma descritta — il seguito rivolto a Gas entra nella storia (`registra_seguito`) e con un seguito in finestra in_sottofondo va alla firma (T105V1f). Il residuo (seguito con risposta ma non salvato) `CHIUSO`: `annulla_via()` (T105V1h, due test del server) — commit bfd6f0e6.
- **Bot #542 V-2 BASSA («Vado?» scritto a testo apriva il via)**: `FATTA` — conta solo la risposta detta a voce (`CHIAVE_DETTO_A_VOCE`, T105V1g).
- **Bot #542 su 8de18abb, V-1 MEDIA («a che punto sei?» nel seguito saltava il filtro della stanza)**: `FATTA` — risposta dal codice solo con la parola di attivazione (8f3a12e0, test del server).
- **Bot #542 su 8de18abb, V-2 BASSA («ok grazie», «bene» valevano come sì)**: `FATTA` — niente «grazie», «bene» solo in «va bene».
- **Conflitti con main**: `FATTA` — merge di main (solo reports e memoria del revisore); poi di nuovo dopo #545 e #546 (41d9e7f3, codice di main in brains/claude_cli.py e clients/voice/ascolto.py: review di merge #1054-S APPROVATO).
- **Verifica esterna su 25924cc8, V-1 MEDIA e V-2 BASSA**: `FATTA` — «a che punto sei?» dal codice solo con complementi sui compiti (le domande su clienti e trattative vanno al cervello); niente anticipo sulla frase col «Vado?» (2129aaf2).
- **Bot e verifica esterna su 2c3a11da, MEDIE**: `FATTA` — senza schermo, se il primo paragrafo chiude con «Vado?», si dice solo quello e il «Vado?» è l'ultima frase (anche nella risposta audio intera); con un seguito in finestra la frase fissa del sì nel seguito annuncia la conferma su Telegram (524030df).
- **Verifica esterna su 0d2454f8, V-1 e V-2 MEDIA**: `FATTA` — il «Vado?» tagliato dal parlato si dice in coda (dopo «Il resto è a schermo.»), «pausa»/«basta» ed errore del seguito annullano il via (4b4f779b).
- **Bot su 6bd38d67, V-1 e V-3 BASSE (chieste da M1)**: `FATTA` — «Sì?», «Sì, 2», «perfetto» o «esatto» da soli non sono un via; «Vado?» deve chiudere la parte detta (b713d354).

Review: #1047-S APPROVATO CON RISERVE (R-1047S-1 corretta; R-1047S-2/3/4 BASSE); #1048-S APPROVATO CON RISERVE (R-1048S-1/2 BASSE, direzione sicura); #1049-S e #1050-S APPROVATO CON RISERVE (R-1049S-1/2, R-1050S-1/2 tutte corrette); #1051-S APPROVATO; #1052-S APPROVATO CON RISERVE (R-1052S-1/2 BASSE, nello stato); #1053-S APPROVATO CON RISERVE (R-1053S-1/2 BASSE); #1054-S (merge) APPROVATO; #1055-S APPROVATO CON RISERVE (R-1055S-1 MEDIA e R-1055S-2 corrette); #1056-S APPROVATO CON RISERVE (R-1056S-1 COSMETICA, poi corretta); #1057-S APPROVATO CON RISERVE (R-1057S-1/2 BASSE); #1058-S APPROVATO CON RISERVE (R-1058S-1/2 BASSE).

Test: tests/test_unit_kernel.py 1453 PASS dopo bfd6f0e6 (round-trip §7 a più turni T105V1a–h); voice_server + telegram_voce 616 passed dopo 2129aaf2; prima: test_unit_voice_server 357 passed, 11 skipped (esecutore) / 368 passed (revisore); sottofondo + telegram_voce + voice_stt 803 passed. 7 mutanti presi (esecutore) + 1 (R-1047S-1).

## Anomalie

- Il codice l'ha scritto un agente esecutore (fermato una volta dal limite settimanale e ripreso); revisore, commit, report e PR fatti da questa sessione.
- Non provato col microfono vero sul Mac.

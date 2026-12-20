# Ultimo report — 2026-12-20 — V1 fetta 1: dalla conversazione a voce al compito in coda

## DECISIONI UMANE RICHIESTE

1. Un «sì» detto nel seguito (subito dopo «Vado?», senza ripetere «Hey Jarvis») deve poter avviare il compito? Oggi no: nel seguito Gas non ha strumenti (scelta di sicurezza R-675-1-M2) e risponde di ridirlo con «Hey Jarvis, vai». Cambiarlo è un cambio di sicurezza.
2. Va bene che a voce anche i compiti a orario («domani alle 8 fai X») passino dal «Vado?»?
3. Merge della PR del ramo `claude/voce-v1-progetto` secondo CLAUDE.md §10 (tocca il kernel e il server voce).
4. Dopo il merge, sul Mac: `git pull` in `~/Gas`, riavvio del server voce e del bot Telegram.

## Esito

- **Conversazione guidata a voce (domande → piano breve → «Vado?»)**: `FATTA` — istruzione `_PROGETTO_VOCE` nel turno parlato.
- **Solo un sì vero dell'operatore avvia il compito**: `FATTA` — in gas.py `e_si_al_via` e `chiede_il_via`; a voce, senza firma, `in_sottofondo` senza via risponde `VIA_VOCE_MANCANTE`; il via vale per un solo compito; cancello e firme invariati (con finestra contaminata si va ancora alla firma); «Vado?» contato solo nella parte detta (R-1047S-1, ec45ac28).
- **«A che punto sei?»**: `FATTA` — risposta dal codice (passi fatti, percentuale, coda, ultimo finito; mai il testo dei passi); `/coda` mostra i passi.
- **Avviso a fine lavoro**: `C'ERA GIÀ` — Telegram subito, a voce alla prossima attivazione.
- **Sì nel seguito**: risposta fissa, nessun avvio (vedi decisione 1).
- **Riga «Priorità dell'operatore V1-V5» nello stato (bot #540 V-2)**: `FATTA`.

Review: #1047-S APPROVATO CON RISERVE (R-1047S-1 corretta; R-1047S-2/3/4 BASSE); #1048-S APPROVATO CON RISERVE (R-1048S-1/2 BASSE, direzione sicura).

Test: tests/test_unit_kernel.py 1450 PASS (round-trip §7 a più turni T105V1a–e); test_unit_voice_server 357 passed, 11 skipped (esecutore) / 368 passed (revisore); sottofondo + telegram_voce + voice_stt 803 passed. 7 mutanti presi (esecutore) + 1 (R-1047S-1).

## Anomalie

- Il codice l'ha scritto un agente esecutore (fermato una volta dal limite settimanale e ripreso); revisore, commit, report e PR fatti da questa sessione.
- Non provato col microfono vero sul Mac.

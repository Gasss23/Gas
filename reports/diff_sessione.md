# Diff della sessione — 2026-12-04 — Mani alla voce: firma dei COMANDO e della RICHIESTA (#435)

Ramo `claude/mani-voce-firma` (PR #435) più il ramo `claude/mani-voce-no-ricontrollo` (PR nuova per H1, H3, H4, H6 della 5ª revisione: `modules/sviluppo/cassetta.py` `coppie_da_difendere` e `_ricontrolla_no` per coppia, `_MEMORIA_NO`, avvisi all'ora, versioni 30 giorni; test in `tests/test_unit_cassetta.py`; piano §7), rispetto a main 078a32af; il 6-12 portato dentro main 51c9828f (#437, CRM a 12: nessun file della firma toccato).

- `modules/sviluppo/firma.py` (nuovo): chiavi, firma e verifica Ed25519 dei COMANDO (con l'id dell'ESITO) e della RICHIESTA (sha256 di titolo e corpo); `problema_chiavi`; `cryptography` caricata in cima (F5).
- `modules/sviluppo/chiave_comandi.pub` (nuovo): chiave pubblica, oggi solo commenti.
- `modules/sviluppo/esiti.py`: COMANDO v2 firmato con campo ESITO; RICHIESTA firmata; `contiene_no`; «mergia N <codice>» e avviso col codice (F1).
- `modules/sviluppo/cassetta.py`: versione letta (SHA corto, «mergia N <sha7>», segno di più versioni che passa ogni ESITO), domanda solo per richieste firmate, NO dopo un MERGIA (N-1, N-3, N-4); la domanda salva SHA e id dell'ESITO; `rispondi_merge` firma su entrambi; `merge_a_voce` con conferma. Terza revisione: codice casuale per ogni avviso con domanda (F1), NO su tutte le richieste e MERGIA ambiguo rifiutato (F2), NO ricontrollati e riscritti se cancellati o modificati (F3, R-928MV-1), NO senza scadenza (F4). Quarta revisione: NO su tutte le richieste con domanda o comando per la PR, anche chiuse, e NO dentro l'annullo (G1); versioni degli SHA, «VERSIONE NUOVA», allarme su 7 cifre uguali, niente MERGIA a voce dopo un altro SHA (G2); riscrittura del NO salvata prima, riprova dopo 10 minuti (G3).
- `modules/sviluppo/richieste.py`: firma la RICHIESTA dopo la creazione.
- `modules/sviluppo/esecutore.py`: `scegli` con titolo e corpo firmati, `verifica N`, `comando_merge` solo per richieste firmate (N-2, N-3); RICHIESTA firmata obbligatoria; il NO vince; comandi solo per l'ultimo ESITO; merge solo dal ramo della richiesta e con verifica-bot success; `verifica N` non valida su richiesta chiusa o annullata.
- `modules/sviluppo/esiti.py` (4ª revisione): 16 cifre di SHA, «VERSIONE NUOVA» nell'avviso.
- `modules/gate/gate.py` (4ª revisione G4): livello 3 per `modules/sviluppo/` e per i file di codice con nome da modulo della stdlib o di cryptography (verifica esterna V-1: solo file di codice).
- `tests/test_unit_gate.py`: test G4.
- `modules/telegram/bot.py`: i vocali «mergia/no N» passano da `merge_a_voce`.
- `gas.py`, `modules/gate/gate.py`: file di stato della cassetta fuori portata e al livello 3; sottocomando `firma-chiavi`.
- `.claude/esecutore_richieste.md`: regole della firma, del NO e del ramo.
- `tests/test_unit_esecutore.py`, `tests/test_unit_cassetta.py`: test della firma, di V-1…V-7, N-1…N-4 e F1…F5 (anche nomi in radice che ombreggiano librerie).
- `tests/test_unit_kernel.py`: T100 con una chiave di prova (la richiesta si firma come sul Mac).
- `reports/mani_voce_piano.md` §7: firma, limite (V-1, R-920MV-1, R-921MV-1, F3), passo 0; seconda, terza, quarta e quinta revisione (LIMITE H1, H2, H3, H5; passo 0bis con H1, H3, H4, H6).
- `reports/stato_progetto.md`: firma e revisione di sicurezza; verdetti finali di #421 e #436 (regola 3).
- `.claude/agents/memoria_revisore.md`: righe #911–#937-MV.

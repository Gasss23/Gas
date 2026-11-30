# Diff della sessione — 2026-11-30 (notte e ricontrollo)

Ramo `claude/nifty-galileo-3k7kbm`, PR #423. Il dettaglio dei file è in `reports/handoff.md` §2.

- `gas.py`: `_esito_firma_in_storia` con la regola nuova; `_esito_coperto_da_clear` e `_tag_serve_nel_riepilogo`; `clear_history` registra il `clear` voluto; nella compressione i tag di esito entrano solo dalla lista filtrata e con un tetto, e il marcatore viene neutralizzato nel testo non-user e nei nomi delle chiamate a strumento; `recupera_esito_firma` dice la causa vera quando l'esito era già stato notificato (ricontrollo, commit `1498c471`).
- `modules/memory/store.py`: tabelle solo-inserimenti `storia_azzerata` ed `esiti_coperti_da_clear` con i loro trigger; `registra_azzeramento_storia` (una transazione) ed `esito_coperto_da_clear`.
- `modules/crm/scheda.py`: lock fra processi (`_blocco`), a capo con le larghezze di Helvetica (`_a_capo`), password confrontata con tutte le fonti, la scheda vecchia si toglie solo se c'è.
- `modules/crm/server.py`: debounce della scheda dall'ultimo cambio; `_prossima_scheda` per riprova e controllo giornaliero; un solo parser (`nome_e_porta`) per l'header Host e per il cookie.
- `scripts/crm/telefono.sh`: lo spegnimento rilegge lo stato dopo `serve off` e non dice «OK» se non si legge o se il collegamento resta.
- `scripts/crm/installa.sh`: avviso che il CRM è spento se la reinstallazione fallisce.
- `scripts/crm/com.gas.crm.plist`: `ThrottleInterval` a 60.
- `reports/crm/guida.md`: precedenza del `.env`, chi raggiunge il Mac, rotazione della password.
- Test: `tests/test_unit_kernel.py` (T78v–T78ah), `tests/test_unit_crm.py` (scheda, debounce, telefono).
- Merge di `origin/main` (`af5e76a2`): lavoro della chat mani alla voce, nessun cambio di logica nostro.

# Diff della sessione — 2026-11-30 (notte)

Ramo `claude/nifty-galileo-3k7kbm`. Il dettaglio dei file è in `reports/handoff.md` §2.

- `gas.py`: raccolta e neutralizzazione dei tag di esito nel riepilogo della storia; `_esito_firma_in_storia`, `_segno_dopo_clear`, `recupera_esito_firma`, `clear_history` che registra il `clear` voluto.
- `modules/memory/store.py`: tabella `storia_azzerata` (append-only, con trigger), `ultimo_azzeramento_storia` per id.
- `modules/crm/scheda.py`: lock fra processi, a capo con larghezze Helvetica, controllo della password su tutte le fonti, scrittura atomica.
- `modules/crm/server.py`: debounce della scheda dall'ultimo cambio; host e cookie con un solo parser.
- `modules/crm/__main__.py`: comando `scheda`, stato all'avvio.
- `scripts/crm/telefono.sh`: spegnimento che rilegge lo stato dopo `off`.
- `scripts/crm/installa.sh`: avviso se la reinstallazione fallisce.
- `scripts/crm/com.gas.crm.plist`: `ThrottleInterval` a 60.
- `reports/crm/guida.md`: precedenza del `.env`, rete e rotazione della password.
- Test: `tests/test_unit_kernel.py` (T78v–T78ae), `tests/test_unit_crm.py`.
- Merge di `origin/main` (`af5e76a2`): nessun cambio di logica nostro, solo l'unione con il lavoro della chat mani alla voce.

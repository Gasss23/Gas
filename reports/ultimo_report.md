# Ultimo report — 2026-12-06 — Coda notte voce 9: test del bot #281 (V-1) e fonte dell'esito della firma (V-2)

## Esito

FATTA. Sotto-chat di M1 (il turno di notte automatico è fermo da fine ottobre). PR #440 aperta con l'etichetta `verifica`, da mergiare da M1. Il 10-12, su richiesta di M1, ho unito main nel ramo.

## Cosa ho fatto

1. **V-1 bot #281 — test mancanti** (`tests/test_unit_kernel.py`, T78ai–T78al): segno nel DB anche nei percorsi di rifiuto, firma non riconosciuta (passando dal click del bridge) e hash non integro; dopo un `clear` voluto nessuna riscrittura, con la cronologia persa l'esito torna in storia; memoria degradata (`available=False`, tabella dei segni illeggibile, memoria senza il metodo): si ripiega sulla cronologia, mai eccezioni né esecuzioni.
2. **V-2 bot #281 — il DB letto più volte** (`gas.py`): `_fonte_esito_firma` restituisce la fonte (cronologia, clear, segno, nessuna) con al più una lettura del segno; `_leggi_segno_esito` usa `getattr` + `callable`; `recupera_esito_firma` non rilegge più il segno (fonte clear: 2 → 1 lettura; riscrittura: 3 → 2, la seconda è il controllo anti-doppione di `_storia_esito_firma`, lasciato apposta). T78am fissa fonte e letture.
3. **Regola invariata**: il revisore ha confrontato vecchio e nuovo codice su 1536 combinazioni (0 differenze) e ucciso 8 mutanti su 8.
4. Review #921-CN: APPROVATO, nessuna riserva. Kernel 1225 → 1241 PASS, 0 FAIL.
5. `reports/coda_notte.md`: voce 9 tolta da «Da fare», «Fatte» aggiornata con la PR #440. `reports/stato_progetto.md` aggiornato.
6. **Merge di main 94f01b80 (#443) nel ramo** (10-12): conflitti solo nei file condivisi, risolti con la regola 3 di `reports/lavoro_parallelo.md`. Review #927-CN APPROVATO CON RISERVE; la sua R-927CN-1 (lo stato non diceva che la #443 è mergiata col verdetto finale del bot) è sistemata in `reports/stato_progetto.md`. Kernel sull'albero unito 1241 PASS, 0 FAIL.
7. Verifica esterna della #440: APPROVATO CON RISERVE, nessun problema di codice; V-1 MEDIA era solo il bot fermo. Seconda verifica esterna e bot sulla testa 66619af1 (10-12): APPROVATO CON RISERVE, solo BASSE e COSMETICHE (il bot sulla #440 ha dato success il 10-12, non il 6-12 come scrivevo). Riserve scritte in `reports/stato_progetto.md`.
8. **Secondo merge di main 7c5b2700 (#439, riallineamento dei documenti)** (10-12): conflitti solo nei report; lo stato è ora la versione snella di main con la #440 tra le PR aperte. Nessun file del perimetro: revisore non richiesto.

## Cosa deve fare M1

1. Merge della PR #440 col sì dell'operatore (verdetto con riserve minori: niente merge autonomo), con CI e bot verdi sulla nuova testa.
2. Fetta di sicurezza (firme): secondo passaggio indipendente nella chat claude.ai col link della PR, come da fine-task §4quater.

## Anomalie

- Nel container il download del modello di embedding (test T30e) si blocca nel proxy a 0 byte: la suite del kernel l'ho eseguita con `HF_HUB_OFFLINE=1`, così il T30e va in SKIP come previsto. In CI il modello si scarica.
- Nota cosmetica del revisore non applicata (non è una riserva): il commento in `recupera_esito_firma` dice «il segno si legge una volta sola» senza citare la seconda lettura del controllo anti-doppione, che è scritta nel test.

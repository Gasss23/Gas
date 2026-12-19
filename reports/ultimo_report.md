# Ultimo report — 2026-12-19 — tetto giornaliero di consumo della voce (PR #526), aggiornata con main (dopo la #519, la #507 e la #509)

## DECISIONI UMANE RICHIESTE

1. Merge della PR #526: l'operatore ha detto «Mergia tutte» il 19-12; la mergia M1 con la CI verde (ramo aggiornato con main daaad1a9, dopo la #509). Il bot dà verifica-bot neutral perché la PR tocca `tests/test_unit_gate.py` (macchina del bot), con verdetto testuale APPROVATO CON RISERVE senza riserve medie o alte; secondo passaggio di M1 OK.
2. Numeri del tetto da scegliere dall'operatore (spento di default): nel `.env` del Mac `GAS_VOCE_TTS_CARATTERI_GIORNO` (caratteri al giorno mandati a ElevenLabs) e `GAS_VOCE_STT_GIORNO` (trascrizioni al giorno a Groq). Dopo il merge: `git pull` in `~/Gas` e riavvio di server voce, ascolto e bot Telegram.

## Aggiornamento del 19-12

- **Terzo merge di main** (dopo il merge della #509, daaad1a9; M1: «Prima del verde, rifai il merge della #526 con main se serve»): merge 8e01b3c1, niente rebase né force-push. Codice unito senza conflitti (la #509 tocca `modules/voice/server.py`, il nuovo `modules/voice/tempi.py`, il suo test e `ci.yml`, nessun file del ramo); conflitti solo in stato e memoria del revisore. Review #1066 APPROVATO CON RISERVE: il revisore ha provato il tetto pieno con la nuova riga TEMPI VOCE (risposta col solo testo, nessun crash, niente testo dell'operatore nel log); R-1066-1 bassa (i turni rifiutati dal tetto abbassano le statistiche di `python -m modules.voice.tempi`) e R-1066-2 bassa (manca il test combinato), nello stato. Test sul codice unito: kernel 1445 PASS, 0 FAIL; server voce, contesto, sintesi, trascrizione, tempi, voce Telegram, cancello 1718 passed.
- Bot su 018e2227: APPROVATO CON RISERVE, neutral, una sola V-1 cosmetica (docstring di `tetto.py`, = R-1059-3 e R-1057-5), nello stato.
- **Secondo merge di main** (dopo il merge della #507, ff2cf804; M1: «Prima del verde, rifai il merge della #526 con main se serve»): merge 44e5e921, niente rebase né force-push. Codice unito senza conflitti (la #507 tocca `clients/voice/`, la unit systemd del bot e i loro test, nessun file del ramo); conflitti solo in stato e memoria del revisore (unione). Review #1065 APPROVATO CON RISERVE: R-1065-1 bassa (la #507 ancora data per aperta nello stato, senza il passo sul Mac per ascolto e pagina) e R-1065-2 cosmetica (riga doppia della #504 portata da main, riga della #526 senza questo aggiornamento): sistemate nello stato. Test sul codice unito: kernel 1445 PASS, 0 FAIL; server voce, contesto, sintesi, trascrizione, ascolto, server, cancello 1922 passed, 2 skipped.
- Riserve del bot sulla head precedente b1265bec (neutral, APPROVATO CON RISERVE, solo basse e una cosmetica) registrate nello stato; la V-4 cosmetica (descrizione della PR ferma a 1323 test) resta: M1 ha detto di non toccare la descrizione.
- **«Mergia tutte» dell'operatore** (via M1): la PR è aggiornata con main dopo il merge della #519 (che contiene la #518) e della #503, con un merge (niente rebase né force-push). Codice unito senza conflitti; conflitti solo nei report e nella memoria del revisore. Review #1064 APPROVATO CON RISERVE (R-1064-1 bassa: PR aperte mancanti nello stato e riserve «dopo la #518/#519» ora eseguibili, sistemate qui; R-1064-2 cosmetica). Test sul codice unito: kernel 1445 PASS, 0 FAIL; sintesi, trascrizione, cancello, voce Telegram, servizio Telegram, sottofondo 1756 passed.
- Il merge lo fa M1 con la CI verde.

## Esito

- **Riserve della #524 nello stato** (le due note cosmetiche del bot sull'head mergiato): `FATTA`.
- **Tetto giornaliero di consumo della voce** (R8, scelto con M1): `FATTA` — `modules/voice/tetto.py`; `synthesize_speech` e `transcribe_audio` rifiutano senza chiamata (429) a tetto raggiunto, i chiamanti ripiegano sul solo testo; conto protetto dal cancello (livello 3); spento di default.
- **R-1057-1 (media)** (le suite pytest consumavano il conto vero con il tetto esportato dal `.env`): `FATTA` — `tests/conftest.py` spegne i tetti e sposta il conto in una cartella finta.
- **R-1058-1** (giorno salvato nel futuro che bloccava il conto): `FATTA` nel terzo giro, su richiesta del secondo passaggio di M1 (review #1059).
- **Verifica esterna V-1** (`.gas_voce_uso` assente dai percorsi vietati di `gas.py`, segnata media): docstring corretta; sondata dal revisore #1059 a cancello saltato, il conto è negato da due controlli e manca solo il terzo strato (bassa, = R-1057-5, dopo la #518/#519).
- **R-1057-5** (ascolto senza schermo, `gas.py` e T68s del kernel senza `.gas_voce_uso`) e il test di concorrenza: `DEFERITA — file della #518/#519 o basse, nello stato`.

Review: #1057, #1058 e #1059 APPROVATO CON RISERVE (aperte R-1059-1/2, R-1057-2 e R-1057-5 basse, R-1059-3 e R-1058-2/3 cosmetiche, nello stato).

Test: TTS + STT + cancello + voce Telegram 1328 passed (prima 1307, contati su main).

## Anomalie

- Nel rebase su main dopo il merge della #524 la memoria del revisore era in conflitto (righe in coda allo stesso punto): risolto tenendo le righe dei due lati.

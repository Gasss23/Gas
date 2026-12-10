# Ultimo report — 2026-12-10 — Messaggio del mattino a lista bianca (PR #444, sotto-chat di M1)

## DECISIONI UMANE RICHIESTE

1. **Merge della PR #444** (https://github.com/Gasss23/Gas/pull/444): l'operatore ha detto «mergia 444» e il merge lo fa M1 con CI e bot verdi. È una fetta di sicurezza: serve anche il secondo passaggio nella chat claude.ai.

## Esito per fetta

Decisione dell'operatore del 2026-12-10, via M1: niente testo libero nel messaggio di notte.
- **Riallineamento a main** — FATTA. Merge di origin/main 564788b8 (#450, #440) con conflitti solo nei report, risolti con la regola 3. Review #943-MERGE-444 APPROVATO CON RISERVE (R-943M-1: lo stato non segnava come mergiate la #440 e la #450, corretto in questo commit).
- **Secondo riallineamento a main 48457a13** (#442, #445, #446, #452, #455) — FATTA su richiesta di M1, dopo il «mergia 444» dell'operatore. Merge `5bae2cbe`, conflitti solo nei report e nella memoria del revisore (regola 3). Review #949-MERGE-444 APPROVATO CON RISERVE: R-949M-1 (stato con le PR mergiate ancora fra le aperte) è corretta in questo commit. La notte funziona coi cambi di main: firme e simboli di gas.py invariati, il «Cervello forte fermo» resta un guasto esterno.
- **Quarto riallineamento a main 488899a0** (#454) — FATTA su richiesta di M1. Merge `4d5841b1`, conflitti nello stato, nella memoria e nei report (regola 3). Review #958-R7-merge APPROVATO. Test sull'albero unito: notte 279 passed, kernel 1302 PASS, 0 FAIL.
- **Terzo riallineamento a main b522727c** (#447, #456, #453) — FATTA su richiesta di M1 (l'operatore ha già detto sì al merge). Merge `e83f3e8e`, conflitti solo nello stato, nella memoria del revisore e nei report (regola 3). Review #956-R7-merge APPROVATO CON RISERVE: R-956-1 (due doppioni ereditati nella memoria) chiusa dal commit della memoria `00545b22`; R-956-2 (riga #440 doppia e PR mergiate fra le aperte nello stato) corretta in questo commit. Test sull'albero unito: notte 279 passed, kernel 1287 PASS, 0 FAIL.
- **Messaggio del mattino a lista bianca** — FATTA. Il messaggio si costruisce solo da codice deterministico con frasi fisse:
  - nome del compito dal catalogo dell'operatore, solo se passa `_NOME_RE` (a-z 0-9 _ -, max 40), altrimenti «voce N»;
  - esito come simbolo fisso (✅ fatto, ❌ fallito, ⏸ saltato; un esito sconosciuto vale ❌);
  - conteggi: tool, durata, negate, firme in attesa, lezioni, avvisi;
  - i numeri del kernel: spesa, Claude, lead, firme.
- **Cose tolte** — il riassunto, il filtro a parole (`filtra_riassunto` e le sue regex), il segno di contaminazione usato solo dal riassunto, i nomi degli strumenti e il testo degli avvisi su Telegram. Restano interi nel riepilogo su disco `.gas_notte/ultimo_giro.md`, marcato NON verificato.
- **Stesse regole per il messaggio dell'arresto duro** (`componi_messaggio_interrotto`) — FATTA.
- **Compiti saltati** — FATTA (R-944R7-1 MEDIA del revisore). I compiti saltati (tetto di tempo, pausa, crash ripetuti) hanno una riga «⏸ saltato» e c'è il totale «saltati: N». Il tipo d'errore passa solo se è un identificatore. Lo stato contiene solo interi.
- **Test** — FATTA. `test_mattino_testo_iniettato_mai_nel_messaggio` mette una frase iniettata in ogni campo dell'esito e controlla che non compaia mai nei tre messaggi: mattino, soli conteggi, arresto. Ci sono anche test sui simboli, su «voce N» e sugli avvisi solo contati. I test del filtro sono tolti.
- **Interpretazione** — il giro di notte non legge `reports/coda_notte.md`, quindi «titolo/numero della voce» è il nome del compito dal catalogo dell'operatore (`~/.gas_notte.yaml`, fuori dalla cartella di Gas). Detto a M1.

## Test

`tests/test_unit_notte.py`: 279 passed (erano 379: la differenza sono i test del filtro tolti). `test_unit_gate`, `test_unit_manutenzione`, `test_unit_voice_stt`: 1082 passed. Suite del kernel sull'albero unito con main 48457a13: 1257 PASS, 0 FAIL.

## Anomalie

Nessuna.

# Ultimo report — ingresso di `claude -p` reso inerte (fetta di sicurezza)

**Data:** 2026-12-22 · **Chat:** sotto-chat latenza voce di M1 · **Ramo:** `claude/cli-ingresso-inerte`

## Cosa ho fatto

1. La verifica esterna sulla #545 ha trovato un problema PREESISTENTE: c'era già su main, non l'ha portato la #545. Riguarda come `claude -p` tratta una «@» a inizio parola nel testo che riceve su stdin. L'ho confermato con la CLI vera, sia nel testo scritto sia a voce. Il file di sistema non è toccato dal problema.
2. Correzione in `brains/claude_cli.py`:
   - in tutto il testo della trascrizione (utente, modello, risultati degli strumenti) ogni «@» non preceduta da una lettera o una cifra diventa «＠» (U+FF20). Gli indirizzi email restano intatti;
   - nelle risposte, negli argomenti e nell'anticipo a voce «＠» torna «@», e il file di sistema lo spiega al modello.
3. Prove con la CLI vera:
   - dopo la correzione, 16 prove su 16 senza fuga;
   - una copia di file con `@property` e `@mario_rossi` resta giusta.
4. Test: `tests/test_unit_claude_cli.py` 89 passed (12 nuovi); con `test_unit_crm.py` 342 passed; kernel 1445 PASS, 0 FAIL.
5. Revisore: #1080-L APPROVATO CON RISERVE (R-1080L-1 MEDIA: il modello poteva ricopiare la «＠», chiusa); #1083-L APPROVATO.

## Decisione dell'operatore

È una fetta di sicurezza: il merge lo decide l'operatore, dopo il secondo passaggio indipendente nella chat claude.ai (CLAUDE.md §3-E). Se la #545 arriva su main prima, il conflitto testuale è piccolo.

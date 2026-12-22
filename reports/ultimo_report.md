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
6. Secondo passaggio di M1 (APPROVATO CON RISERVE, solo BASSE e COSMETICHE), richieste fatte:
   - S-2: rimergiato main, che ora contiene la #545. Tenuti tutti e due i gruppi di test e aggiunti 3 test della strada voce, con «@» nel messaggio di sistema e in un risultato di strumento: `_blocco_sistema`, a freddo, col processo pronto, nella ripresa a freddo;
   - S-1: dichiarato come limite nella docstring di `_di_nuovo_chiocciola` che ogni «＠» in uscita torna «@», anche quella già presente nel dato;
   - S-3: aggiunti i casi a capo, tab, 。、？, virgolette e NBSP;
   - S-4: versioni della CLI misurate (2.1.354, 2.1.355) accanto a `_RIFERIMENTO_CLI`;
   - riscritta la frase del file di sistema, che conteneva «@» dopo «, senza nessuna «@».
   Test: `tests/test_unit_claude_cli.py` 129 passed; kernel 1445 PASS, 0 FAIL. Revisore #1086-L: due note su un test, corrette.

## Decisione dell'operatore

È una fetta di sicurezza. Il secondo passaggio l'ha fatto M1 (APPROVATO CON RISERVE, solo BASSE e COSMETICHE): ha detto che la mergia lui quando è verde.

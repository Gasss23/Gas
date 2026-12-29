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
7. Secondo passaggio di M1 su 6213e2a3: BOCCIATO (https://github.com/Gasss23/Gas/pull/548#issuecomment-8082528532), S-1 ALTA riprodotta. Una «@» seguita da U+001C-U+001F o U+0085 restava aperta: per Python sono spazi, per la CLI no. L'ho riprodotta anch'io (CLI 2.1.358, API finta che registra la richiesta).
   - Correzione: `_RIFERIMENTO_CLI = (?<![A-Za-z0-9])@`. Non guarda più cosa segue la «@» e lascia la «@» solo dopo una lettera o cifra ASCII: è più severa del suggerimento di M1.
   - Prove con la CLI vera e l'API finta: 211 casi con la regola nuova, 0 fughe; anche le 62 lettere e cifre ASCII prima di una «@» non convertita, cioè le email, non leggono nulla. Sonda rilanciabile `reports/sonde_ingresso_cli.py`: controllo grezzo FUGA, 88 casi 0 fughe.
   - S-2: oracolo nei test senza regex (`_rif_aperto`) provato su ogni carattere 0x0000-0x30FF prima e dopo la «@»; test del ripiego senza `--input-format`.
   - Test: `tests/test_unit_claude_cli.py` 140 passed; kernel 1445 PASS, 0 FAIL. Revisore #1090-L.
8. 29-12: rimergiato main e corretto il bot su 0c939adf, che aveva dato BOCCIATO per due motivi:
   - V-1 ALTA: handoff-check rosso, perché l'ultimo verdetto nell'handoff citava una sola riga di codice. Nuovo giro del revisore, #1130-L APPROVATO, con le citazioni;
   - V-2 BASSA: tolte le righe vecchie dallo stato.
   Test: claude_cli 140 passed, kernel 1453 PASS, 0 FAIL.

## Decisione dell'operatore

È una fetta di sicurezza. Il secondo passaggio di M1 l'aveva bocciata (S-1 ALTA). Ora la correzione è fatta e M1 rifà il secondo passaggio; se è OK, la mergia lui.

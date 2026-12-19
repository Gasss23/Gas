# Ultimo report — 2026-12-19 — falso rosso del bot: gravità di altre verifiche solo tra «» nel prompt (PR #510), aggiornata con main (dopo la #526 e dopo la #528)

## DECISIONI UMANE RICHIESTE

1. Merge della PR #510 (ramo `claude/bot-gravita-maiuscola`): tocca la macchina del bot (`.github/workflows/verifica-bot.yml`, `tests/test_unit_verifica_bot.py`), quindi il check `verifica-bot` è neutral e il merge lo decide l'operatore (CLAUDE.md §10). Il 19-12 l'operatore ha detto «Mergia tutte»: la mergia M1 con la CI verde.

## Aggiornamento del 19-12

- **Secondo merge di main** (dopo il merge della #528, 807090e7; M1: «la #510 è di nuovo in conflitto»): merge fee991b0, niente rebase né force-push. La #528 tocca solo report, memoria del revisore e bacheca: nessun file del perimetro di review nel merge, revisore non richiesto. Nello stato preso il lato main (riscritto dalla chat CRM, che aveva già registrato i verdetti finali del bot su #519 e #526: tolto il mio doppione sulla #519), con sopra la riga #510 aggiornata, la #528 tra le mergiate e le PR aperte ricontrollate via API (#529, #510, #413).
- **Merge di main** (dopo il merge della #526, 4207fd6c; ordine di M1: #519, #526, poi #510): merge 809d23a9, niente rebase né force-push. Codice unito senza conflitti (main non tocca dalla base né il workflow del bot né il suo test né `scripts/bot_esito.py`); conflitti solo in report, memoria del revisore e bacheca (unione). Review #1067-BOT-merge APPROVATO CON RISERVE: il revisore ha rifatto la prova di mutazione (col prompt di main il test fallisce, col prompt del ramo passa); R-1067BOTm-1 cosmetica (fonti del bot e della verifica esterna nella riga #510 dello stato), sistemata. Test: suite del bot + handoff 1086 passed.
- Nello stato, con questo merge: #526 tra le mergiate (riserve tra le aperte, con la V-1 bassa del bot su acf06eac: test del tetto sensibili alla mezzanotte), passo sul Mac per la #526, V-2 bassa del bot sull'head mergiato della #519 (`riprendi_al_boot` non guarda la pausa).

## Esito

- **Falso rosso della #494 su 0b2315b3 (richiesta di M1)**: `FATTA` — causa: nel corpo della V-2 (BASSA) il bot scriveva in maiuscolo la gravità di una verifica vecchia; il classificatore, prudente per progetto, l'ha letta come gravità del finding. Decisione di M1 (opzione A): solo il prompt, niente allentamento del classificatore (`scripts/bot_esito.py` invariato). Il prompt chiede ora la gravità di altre verifiche o PR tra «», una parola sola in minuscolo, a metà frase e fuori da parentesi (esempio: la verifica della #490 l'aveva lasciata «media»); mai nuda, tra parentesi o a inizio riga.
- **Test**: `FATTA` — `test_494_gravita_di_una_verifica_vecchia_nel_corpo` fissa la regola, prova che la riga vera della #494 resta bloccante, che le forme prescritte passano e quelle vietate bloccano, e che il bot può citare la regola senza falso rosso (R-992BOT-1).
- **Allentare il classificatore (opzione B)**: `SALTATA — esclusa da M1`.

Review: #1024-BOT, #1026-BOT, #1029-BOT APPROVATO CON RISERVE (R-1024BOT-1 e R-1026BOT-1 BASSE chiuse; aperte solo cosmetiche R-1029BOT-1..3, nello stato).

Test: `tests/test_unit_verifica_bot.py` 1042 passed.

## Limiti

- La regola vale dal merge: il bot legge il prompt da main. Che il modello la segua si vedrà solo sui giri veri.
- Il bot che cita righe di test con la gravità maiuscola tra virgolette dritte su una riga a sé resta bloccante (caso preesistente).

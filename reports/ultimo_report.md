# Ultimo report — 2026-12-24 notte — lista da approvare e invio automatico gratuito dal Mac (canale C), testi approvati nel CRM (chat CRM)

## DECISIONI UMANE RICHIESTE

1. **Accettazione scritta del rischio della C** (blocco del numero di sempre) prima del primo invio vero (decisione 40). Fino ad allora l'invio resta spento (`GAS_CRM_WHATSAPP_AUTO` non impostato).
2. **Controllo dell'esperto** sulla frase «si sta rivelando veramente molto interessante» del testo 3 prima dell'uso (decisione 39; R-1087CRM-6).
3. **Backup delle chat di WhatsApp sull'iPhone** attivo prima della prova (precauzione della decisione 40).
4. **Permesso Accessibilità** sul Mac per l'app che lancia l'invio, e prova `invio-prova` a invio spento sul numero dell'operatore e su un numero finto `+39000…` (la lancia la chat CRM sul Mac).
5. **Clienti e consenso nel CRM**: nella lista entrano solo clienti attivi con consenso ai messaggi segnato, senza STOP e col numero; al 10-12 il CRM non aveva ancora clienti (stato, «Fatti sul Mac»).
6. **Merge della PR con la riga di CLAUDE.md** (decisione 41; tocca la macchina del bot: decide l'operatore), da aprire dopo questa.
7. **Tailscale** su Mac e iPhone per la dashboard dal telefono (sul Mac non c'è).

## Esito

- **Testi approvati nel CRM** (decisioni 37 e 39): il «servizio nuovo» usa il testo 3 dell'operatore al livello 1 (principale), il testo 1 al 2, il testo 2 al 3; niente nomi di servizi; maiuscola dopo «!» nel testo 1 (V-3 COSMETICA della #551). Ogni proposta salva il modello del testo (`messaggi.modello_di`); un testo riscritto o corretto lo perde: `FATTA`.
- **Lista da approvare** (decisioni 29, 32, 33): `lista-prepara` (solo testi approvati e clienti contattabili; nella lista solo nome e proposta), `lista-togli` («Modifica»), `lista-approva` («Va bene»), `lista-annulla` («Non va bene»), `lista-mostra` con l'esito di ogni riga: `FATTA`.
- **Invio automatico gratuito dal Mac, canale C** (decisione 40, `modules/crm/invio.py`): apre la chat in WhatsApp col testo e preme Invio solo con WhatsApp in primo piano; spento finché non c'è `GAS_CRM_WHATSAPP_AUTO=1`; fascia oraria, stop di emergenza (`invio-stop` / `invio-riprendi`), impronta del testo ricontrollata nella transazione, tetto anti-blocco, pause variabili, stop al primo errore, `--attendi` per riprendere da solo dopo orario e tetto, `invio-prova`: `FATTA` (codice e test; prova sul Mac vero DEFERITA — servono le condizioni sopra).
- **Bottoni su Telegram per la lista**: `DEFERITA` — zona di M1 (decisione 32); il CRM ha già i comandi da collegare.
- **Note della #553**: V-2 COSMETICA (ordine dei punti 4 e 5 nella proposta) corretta; V-3 COSMETICA superata (report riscritti): `FATTA`.
- **Review #1087-CRM**: primo giro APPROVATO CON RISERVE (2 MEDIE, 5 BASSE/COSMETICHE), secondo giro APPROVATO CON RISERVE (una BASSA, una COSMETICA), tutte corrette nella stessa fetta; terzo giro APPROVATO senza finding (verdetti integrali nell'handoff §4). PR #554.

## Test

- `tests/test_unit_crm.py`: 277 passati (erano 253 su main: 3 test aggiornati ai testi nuovi, 24 nuovi). Anche con `GAS_CRM_INVIO_ORE`, `GAS_CRM_WHATSAPP_AUTO` e `GAS_CRM_INVIO_PAUSA` esportati.
- `tests/test_unit_kernel.py`: 1445 PASS, 0 FAIL.

## Anomalie

- Limite dichiarato del canale C: dopo Invio non si legge la chat; «inviata» vuol dire solo «Invio premuto con WhatsApp in primo piano». Un numero che non è su WhatsApp dà un avviso: ci si aspetta che Invio lo chiuda senza mandare niente, con la riga «inviata» lo stesso (da verificare alla prima prova con l'invio acceso).
- Il comportamento reale di WhatsApp per Mac (`whatsapp://send`, permessi di macOS) non è provato: il container è Linux e di notte non si è lanciato nulla sul Mac.

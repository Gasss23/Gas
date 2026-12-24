# Ultimo report — 2026-12-24 — lista da approvare e invio automatico gratuito dal Mac (canale C), testi approvati nel CRM, correzioni dopo bot e verifica esterna (PR #554, chat CRM)

## DECISIONI UMANE RICHIESTE

1. **Accettazione scritta del rischio della C** (blocco del numero di sempre) prima del primo invio vero (decisione 40). Fino ad allora l'invio resta spento (`GAS_CRM_WHATSAPP_AUTO` non impostato).
2. **Controllo dell'esperto** sulla frase «si sta rivelando veramente molto interessante» del testo 3 prima dell'uso (decisione 39).
3. **Backup delle chat di WhatsApp sull'iPhone** attivo prima della prova (precauzione della decisione 40).
4. **Permesso Accessibilità** sul Mac per l'app che lancia l'invio, e prova `invio-prova` a invio spento sul numero dell'operatore (due volte di seguito: il testo deve comparire una volta sola) e su un numero finto `+39000…`: la prova dice anche se il permesso c'è (la lancia la chat CRM sul Mac dopo il pull).
5. **`--attendi` sì o no** (R-1092CRM-4): con `--attendi` il Mac resta sbloccato, con lo schermo acceso e WhatsApp aperto, anche nelle attese fuori orario o per il tetto (fino a 3 giorni). Senza `--attendi` l'invio si ferma al tetto e si rilancia a mano.
6. **Durante l'invio il Mac non si usa**: se si tocca tastiera o mouse dopo che la chat si è aperta, Invio non viene premuto e l'invio si ferma (R-1090CRM-1).
7. **Clienti e consenso nel CRM**: nella lista entrano solo clienti attivi con consenso ai messaggi segnato, senza STOP e col numero; al 10-12 il CRM non aveva ancora clienti.
8. **Merge della PR con la riga di CLAUDE.md** (decisione 41; tocca la macchina del bot: decide l'operatore), da aprire dopo questa.

## Esito

- **Testi approvati nel CRM** (decisioni 37 e 39): il «servizio nuovo» usa il testo 3 dell'operatore al livello 1 (principale), il testo 1 al 2, il testo 2 al 3; niente nomi di servizi. Ogni proposta salva il modello del testo (`messaggi.modello_di`); un testo riscritto o corretto lo perde: `FATTA`.
- **Lista da approvare** (decisioni 29, 32, 33): `lista-prepara` (solo testi approvati e clienti contattabili; nella lista solo nome e proposta; se non c'è niente dice perché), `lista-togli` («Modifica»), `lista-approva` («Va bene»), `lista-annulla` («Non va bene»), `lista-mostra` con l'esito di ogni riga. L'ok vale 72 ore (scaduto, la lista si annulla da sola); una persona sta in una sola lista approvata: `FATTA`.
- **Invio automatico gratuito dal Mac, canale C** (decisione 40, `modules/crm/invio.py`): apre la chat in WhatsApp col testo e preme Invio solo se WhatsApp è in primo piano, lo schermo è sbloccato e nessuno ha toccato tastiera o mouse da quando la chat si è aperta; permesso Accessibilità provato prima di segnare qualsiasi messaggio; un solo invio alla volta (lucchetto); spento finché non c'è `GAS_CRM_WHATSAPP_AUTO=1`; fascia oraria, stop di emergenza (`invio-stop` / `invio-riprendi`), impronta del testo ricontrollata nella transazione, tetto anti-blocco, pause variabili, stop al primo errore, `--attendi` (con `--max` sul totale) e `caffeinate`; un testo scritto in un mese passato non parte (la scansione lo rifà se il cliente ha ancora i requisiti); se Invio di sicuro non è partito (tastiera, schermo, WhatsApp non davanti, chat non aperta) la proposta torna da approvare, se non si sa resta «inviata» da controllare; un giro interrotto segna «errore: esito sconosciuto»; al più 200 messaggi per lista; `invio-prova`: `FATTA` (codice e test; prova sul Mac vero `DEFERITA` — servono le condizioni sopra).
- **Bot sulla #554 su ec295668** (NON approvata, pullrequestreview-6490520670): V-1 MEDIA (due `lista-invia` insieme) e V-2 COSMETICA (numero dei test) corrette: `FATTA`.
- **Verifica esterna su ec295668** (APPROVATO CON RISERVE, https://github.com/Gasss23/Gas/pull/554#issuecomment-8019690220): V-1, V-2, V-3 MEDIE, V-4, V-5 BASSE, V-6, V-7 COSMETICHE tutte corrette (vedi sopra): `FATTA`.
- **Bot su 224589b4** (APPROVATA, pullrequestreview-6497787988: V-1, V-2 BASSE, V-3 COSMETICA) e **verifica esterna su 224589b4** (APPROVATO CON RISERVE, https://github.com/Gasss23/Gas/pull/554#issuecomment-8037220274: V-1 MEDIA proposta «inviata» per sempre quando Invio non è partito; V-2 uscita di `ioreg` non decodificabile; V-3 lista chiusa senza righe lette; V-4 oltre 200 proposte; V-5 «la scansione lo rifà» non sempre vero; V-6 numero «60 test» e descrizione della PR): tutte corrette, descrizione della PR aggiornata: `FATTA`.
- **Bot su fbb1a862** (APPROVATA, pullrequestreview-6498205136: V-1 BASSA, un errore proprio sul tasto Invio era trattato come «di sicuro non partito», rischio di doppio invio; V-2 COSMETICA `--max 0`) e **terza verifica esterna su fbb1a862** (APPROVATO CON RISERVE, copia pubblicata dall'agente principale perché la verifica non è riuscita a pubblicarla: https://github.com/Gasss23/Gas/pull/554#issuecomment-8038963557; V-1 la stessa del bot, V-2 BASSA lista che restava aperta con l'errore sull'ultima riga, V-3 BASSA bozza non segnalata per alcuni errori, V-4…V-6 COSMETICHE): tutte corrette; ora sono «sicuri» solo gli errori riconosciuti che vengono prima del tasto: `FATTA`.
- **Revisore**: #1087…#1089-CRM sul primo commit (terzo giro APPROVATO); #1090…#1097-CRM sulle correzioni (#1094-CRM ha trovato che il messaggio d'errore diceva «mandalo a mano» mentre la proposta tornava da approvare: doppio invio; ora dice di cancellare la bozza e non mandarla a mano), che hanno trovato in più i tasti dell'operatore nel messaggio (R-1090CRM-1 MEDIA), lo schermo bloccato, il vicolo cieco delle liste scadute e test da stringere, tutti corretti (verdetti integrali nell'handoff §4).
- **`.gitignore`**: aggiunta `.gas_crm_invio*` (file condiviso: riga in bacheca): `FATTA`.
- **Bottoni su Telegram per la lista**: `DEFERITA` — zona di M1 (decisione 32); il CRM ha già i comandi da collegare.

## Test

- `tests/test_unit_crm.py`: 316 passati (erano 253 su main: 3 test aggiornati ai testi nuovi, 63 nuovi). Il file intero passa (316) anche con le cinque variabili dell'invio esportate (`GAS_CRM_WHATSAPP_AUTO`, `GAS_CRM_INVIO_ORE`, `GAS_CRM_INVIO_PAUSA`, `GAS_CRM_INVII_PER_LOTTO`, `GAS_CRM_LOTTO_MINUTI`). Il «60 test dell'invio» scritto nel giro prima era il numero di una selezione `-k` con più parole chiave, non riproducibile così com'era scritto (V-6 della seconda verifica): tolto.
- `tests/test_unit_kernel.py`: 1445 PASS, 0 FAIL.

## Anomalie

- Limite dichiarato del canale C: dopo Invio non si legge la chat; «inviata» vuol dire solo «Invio premuto con WhatsApp in primo piano, schermo sbloccato e nessuno alla tastiera». Un numero che non è su WhatsApp dà un avviso: ci si aspetta che Invio lo chiuda senza mandare niente, con la riga «inviata» lo stesso (da verificare alla prima prova con l'invio acceso).
- Il comportamento reale di WhatsApp per Mac (`whatsapp://send`, permessi di macOS, `HIDIdleTime`, chiave dello schermo bloccato, `caffeinate`) non è provato: il container è Linux e non si è lanciato nulla sul Mac.

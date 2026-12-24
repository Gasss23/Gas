# Ultimo report — 2026-12-24 sera — #554 mergiata, Mac aggiornato, chiuse le note BASSE rimaste sull'invio automatico C (chat CRM)

## DECISIONI UMANE RICHIESTE

1. **Accettazione scritta del rischio della C** (blocco del numero di sempre) prima del primo invio vero (decisione 40). Fino ad allora l'invio resta spento (`GAS_CRM_WHATSAPP_AUTO` non c'è nel `.env` del Mac: controllato).
2. **Controllo dell'esperto** sulla frase «si sta rivelando veramente molto interessante» del testo 3 prima dell'uso (decisione 39).
3. **Backup delle chat di WhatsApp sull'iPhone**, **permesso Accessibilità** sul Mac e **il tuo numero in `GAS_CRM_NUMERO_PROVA`** nel `.env` prima delle prove: con l'invio acceso la prova manda davvero, e solo a quel numero.
4. **`--attendi` sì o no** (R-1092CRM-4) e **Mac da non usare durante l'invio** (R-1090CRM-1).
5. **Clienti e consenso nel CRM**: nella lista entrano solo clienti attivi con consenso segnato, senza STOP e col numero.
6. **Merge della PR con la riga di CLAUDE.md** (decisione 41; tocca la macchina del bot: decide l'operatore), da aprire dopo questa.

## Esito

- **#554 mergiata** (c22b2f40) col merge autonomo esteso di CLAUDE.md §10: bot (pullrequestreview-6498920651) e quarta verifica esterna (https://github.com/Gasss23/Gas/pull/554#issuecomment-8040711997) APPROVATO CON RISERVE, solo BASSE e COSMETICHE; `verifica-bot`, `unit-suite`, `handoff-check` success; nessun conflitto; token non admin (`avviso_token_admin.sh --blocco` OK); bacheca letta da main: `FATTA`.
- **Mac**: `git pull --ff-only` a c22b2f40 e CRM riavviato dalla chat CRM (regola 6); `modules.crm.invio` si importa, interruttore spento. In `launchctl list` `com.gas.telegram` e `com.gas.notte` hanno l'ultimo codice d'uscita 1: zona di M1, non toccati, segnalato in bacheca: `FATTA`.
- **Ripristino e riga della lista nella stessa transazione** (R-1095CRM-1): se Invio di sicuro non è partito, la proposta torna da approvare e la riga dice perché, insieme; se non si riesce, la proposta resta «inviata» e la riga dice «non ripristinata» (mai «torna da approvare»): `FATTA`.
- **Errori prima del tasto Invio sempre «sicuri»** (V-1 della quarta verifica esterna): nello script tutto ciò che viene prima del tasto sta in un blocco a parte; ogni errore lì (non solo i quattro riconosciuti) dice «Invio NON premuto» e la proposta torna da approvare, invece di bruciarne una a ogni rilancio. L'errore sul tasto resta sempre incerto: `FATTA`.
- **`invio-prova` con l'invio acceso solo al tuo numero** (V-1 del bot su eccfbe8f): con l'interruttore acceso la prova manda davvero, quindi parte solo verso `GAS_CRM_NUMERO_PROVA`; a invio spento resta una bozza su qualsiasi numero (anche il finto `+39000…`). Guida e testa del modulo aggiornate: `FATTA`.
- **Riassunto che dice «lista chiusa»** con l'errore sull'ultima riga (V-2 del bot, R-1096CRM-3): `FATTA`.
- **Test** per WhatsApp mancante (V-2 della quarta verifica) e per gli errori prima del tasto; tolti un `tmp_path` inutile e le righe vuote in più: `FATTA`.
- **Revisore**: review #1098-CRM (R-1098CRM-1 BASSA: se il ripristino falliva, la riga diceva «mandala dalla scheda», cosa impossibile per una proposta «inviata» → ora la nota segue lo stato vero: ancora «inviata» = premi Invio tu sulla bozza o cancellala; cambiata = cancellala e non mandarla; R-1098CRM-2 COSMETICA: 7098 nei commenti e nella guida, numero di prova sbagliato che nomina l'impostazione), #1099-CRM (solo COSMETICHE, corrette: la nota non si porta più dietro «non mandarlo a mano»; il suo testo integrale è andato perso in un riavvio del contenitore, resta la riga della sua memoria) e #1100-CRM sul diff finale, verdetti nell'handoff §4.
- **Script di Invio compilato sul Mac** con `osacompile` (solo compilato, non eseguito): compila, e anche quello del permesso; la lettura dell'inattività (`ioreg`) funziona: `FATTA`.

## Test

- `tests/test_unit_crm.py`: 321 passati (316 su main: 5 nuovi, 3 aggiornati). Il file intero passa anche con le variabili dell'invio esportate, compresa `GAS_CRM_NUMERO_PROVA`.
- `tests/test_unit_kernel.py`: 1445 PASS, 0 FAIL.

## Limiti dichiarati

- Comportamento reale di WhatsApp per Mac, AppleScript e `caffeinate` non provato: lo script ora compila sul Mac, ma non è mai stato eseguito. Prima della prima lista: `invio-prova` a invio spento (due volte), poi acceso sul tuo numero.
- La quarta verifica esterna ha visto che il nome visualizzato di WhatsApp ha davanti un carattere invisibile: se System Events usasse quello, Invio non partirebbe mai (direzione sicura); si vede alla prima prova.
- L'handoff della #554 (su main) aveva i verdetti #1090…#1093-CRM incollati due volte; questo handoff lo sostituisce.

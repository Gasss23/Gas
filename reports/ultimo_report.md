# Ultimo report — R2 salvavita del cervello forte (6 dicembre 2026)

Sotto-chat di M1, ramo `claude/r2-budget-settimanale`, PR #442. Compito: le voci ⏳ di `reports/roadmap.md` §R2. A metà fetta l'operatore ha cambiato la decisione (via M1): niente budget settimanale né quota del 20%, solo un salvavita giornaliero al 25% del limite settimanale stimato.

## DECISIONI UMANE RICHIESTE

1. Merge della PR #442: lo chiede M1 all'operatore (verdetti con riserve).
2. Dopo il merge, sul Mac, riavviare bot Telegram, server voce e CRM: finché girano col codice di prima si fermano a 4,60 $ invece di 5,75 $ e non mandano l'avviso su Telegram.
3. Facoltativo: ritarare la stima del limite settimanale (23,00 $) come spiegato in `reports/r2_salvavita_forte.md`, e mettere `GAS_CLAUDE_CLI_TETTO_USD` nel `.env`.

## Esito per fetta

1. **Riverifica delle regole dell'abbonamento** — FATTA. Pagine ufficiali rilette il 6 dicembre: nessun cambiamento per la via B. Esito in `reports/r2_regole_abbonamento.md`.
2. **Dubbio aperto: come legge Gas il limite residuo** — FATTA. Le letture ufficiali danno l'uso di tutto l'account (sviluppo compreso) e non vanno col token del server: Gas conta da solo il proprio consumo.
3. **Budget settimanale con quota del 20%** — FATTA e poi TOLTA: costruita (commit e96f713, 60aec67), poi sostituita per decisione dell'operatore (commit 139e6679).
4. **Salvavita** — FATTA (139e6679, 6d86cc8a, 6e705ae2). Un solo numero, `GAS_CLAUDE_CLI_TETTO_USD`, default 5,75 $ = 25% di una stima di 23,00 $ a settimana (100 $ al mese di crediti del Max × 12 ÷ 52), rispettato anche se il `.env` lo alza. Al superamento: il forte si ferma, mai ai gratuiti; con `GAS_SOLO_OPUS` acceso Gas si ferma e lo dice; avviso subito su Telegram una volta al giorno; «Riprende domani». Doctor con lo stesso tetto del kernel.
5. **V-1 del bot e della verifica esterna** (tetto alzato nel `.env` ignorato) — FATTA: il numero del `.env` vale sempre.
6. **V-2** (test dipendenti dall'ora) — FATTA: i test T120 e il test CRM bloccano la data.
7. **Merge di main** — FATTO due volte con la regola 3 di `reports/lavoro_parallelo.md`: c81f30f2 (#437, #441, #435) il 6 dicembre (review #927-R2) e 94f01b80 (#443) il 10 dicembre (solo report e documenti del CRM, nessun file del perimetro: revisore non richiesto); poi 7c5b2700 (#439, riallineamento dei documenti), sempre il 10 dicembre, su richiesta di M1. La #442 era in conflitto con main: conflitti solo nei report, quindi revisore non richiesto. Lo stato è quello snello di main, con la voce della #442 e le note della #435.
8. **Coda che rilancia i lavori al tetto** — SALTATA: non richiesta dall'operatore.
9. **Riflessione R9 al tetto** — DEFERITA: voce a parte della roadmap.

## Test

- Suite del kernel sul merge: 1239 PASS, 0 FAIL (main prima del fork: 1225). Girata con `HF_HUB_OFFLINE=1`: nel container il download del modello di embedding si blocca.
- pytest sul merge (crm, sottofondo, claude_cli, notte, gate, dotenv, cassetta, esecutore, esiti, richieste, telegram_voce, verifica_bot): 2979 passati.

## Anomalie

- Ambiente: mancavano le dipendenze (`openai`), installate da `requirements.txt`; il download da Hugging Face si blocca.

Dettagli del disegno, della stima e dei limiti: `reports/r2_salvavita_forte.md`.

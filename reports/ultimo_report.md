# Ultimo report — R2 budget settimanale del cervello forte (6 dicembre 2026)

Sotto-chat di M1, ramo `claude/r2-budget-settimanale`. Compito: le tre voci ⏳ di `reports/roadmap.md` §R2.

## DECISIONI UMANE RICHIESTE

1. **Merge della PR** (lo fa M1). `verifica-bot` dal 4 dicembre finisce in startup_failure su tutte le PR (problema dell'account, in mano a M1): la PR aspetta il bot.
2. **Dopo il merge, sul Mac: riavviare bot Telegram, server voce e CRM** (R-921R2-1). Un processo partito col `gas.py` di prima, alla prima chiamata al forte, riscrive il conto nel formato vecchio e la settimana si perde (il tetto di oggi regge).

Decisioni sui numeri già prese dall'operatore il 6 dicembre (riportate da M1): 23,00 $ a settimana, 20% al giorno, niente coda automatica. Sono i default, modificabili via env.

## Esito per fetta

1. **Riverifica delle regole dell'abbonamento** — FATTA. Pagine ufficiali rilette il 6 dicembre: nessun cambiamento per la via B (`claude -p` col login consuma i limiti del piano; ambiguità §3.7 delle Consumer Terms invariata). Esito in `reports/r2_regole_abbonamento.md`.
2. **Dubbio aperto: come legge Gas il limite residuo** — FATTA. Le letture ufficiali (`/usage` sperimentale, barra di stato, `rate_limit_event`) danno l'uso di tutto l'account (sviluppo compreso) e non vanno col token del server: Gas conta da solo il proprio consumo.
3. **Budget: 20% del limite settimanale al giorno, solo consumo di Gas** — FATTA. Conto per giorno degli ultimi 7 giorni in `.gas_claude_cli_uso.json` (compatibile in lettura col formato di prima); tetto della settimana mobile `GAS_CLAUDE_CLI_TETTO_SETTIMANA_USD` (23,00) e di oggi `GAS_CLAUDE_CLI_QUOTA_GIORNO` (20% → 4,60); `GAS_CLAUDE_CLI_TETTO_USD` resta come tetto in più. Doctor con la riga «conto della settimana».
4. **Al tetto** — FATTA. Lavori semplici ai gratuiti solo con `GAS_SOLO_OPUS=0` (il forte non è nella loro cascata); lavori importanti fermi, mai ai gratuiti. Con `GAS_SOLO_OPUS` acceso Gas si ferma e lo dice, con la data di ripresa. Fermi anche sottofondo, piano del sottofondo, riflessione con dati di clienti e riscritture del CRM.
5. **Riserve della review #921-R2** — FATTE nel secondo commit (review #922-R2): test T120g al tetto vero, `TettoForte` copiabile, limiti nel documento, note cosmetiche.
6. **Coda che rilancia da sola i lavori importanti** — SALTATA: l'operatore ha deciso «niente coda automatica per ora».
7. **Riflessione R9 al tetto** — DEFERITA: voce a parte della roadmap (R9), fuori da questo compito.

## Test

- Suite del kernel: 1243 PASS, 0 FAIL (main: 1225; nuovi T120a–n). Girata con `HF_HUB_OFFLINE=1`: nel container il download del modello di embedding si blocca.
- pytest crm, sottofondo, claude_cli, notte: 767 passati; con gate e dotenv 1618 al primo giro.

## Anomalie

- Ambiente: mancavano le dipendenze (`openai`), installate da `requirements.txt`; il download da Hugging Face si blocca (suite lanciata offline, confronto con main per escludere rossi dell'ambiente: 0 FAIL su entrambi).
- `verifica-bot` in startup_failure dal 4 dicembre (noto, in mano a M1): nessun rilancio fatto.

Dettagli del disegno e limiti: `reports/r2_budget_settimanale.md`.

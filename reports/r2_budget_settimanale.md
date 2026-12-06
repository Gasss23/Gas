# R2 — Budget settimanale del cervello forte (6 dicembre 2026)

> Fetta della sotto-chat di M1 sul ramo `claude/r2-budget-settimanale`. Chiude le tre voci ⏳ di `reports/roadmap.md` §R2: budget al 20% del limite settimanale al giorno, cosa succede al tetto, come Gas legge il limite residuo. Regole dell'abbonamento riverificate lo stesso giorno: `reports/r2_regole_abbonamento.md`.

## Disegno (il più semplice)

**Gas conta da solo il proprio consumo.** Il limite del piano letto da Anthropic (`/usage`, barra di stato, `rate_limit_event`) comprende anche lo sviluppo, che per decisione dell'operatore non deve contare né bloccare Gas; in più la lettura da programma è sperimentale e non funziona col token del server. Dettagli in `r2_regole_abbonamento.md`.

1. **Conto per giorno.** `.gas_claude_cli_uso.json` tiene un importo per giorno degli ultimi 7 giorni (`giorni`), più `giorno`/`usd` di oggi come prima (il codice vecchio lo legge ancora). L'importo è il costo «come se fosse API» che la CLI riporta per ogni chiamata (`total_cost_usd`), come dal 24 ottobre. Ci finiscono solo le chiamate di Gas: chat, Telegram, voce, notte, sottofondo, riflessione, riscritture del CRM.
2. **Tetto della settimana**: `GAS_CLAUDE_CLI_TETTO_SETTIMANA_USD`, default **23,00 $** equivalenti. La settimana è **mobile**: oggi e i 6 giorni prima. Così nessun tratto di 7 giorni lo supera, qualunque sia il giorno in cui il piano azzera il suo limite.
3. **Tetto di oggi**: `GAS_CLAUDE_CLI_QUOTA_GIORNO` per cento del tetto della settimana, default **20%** (decisione dell'operatore) → 4,60 $, lo stesso valore di prima. `GAS_CLAUDE_CLI_TETTO_USD`, se è nel `.env`, resta un tetto in più: vale il più basso.
4. **Controllo prima di ogni chiamata al forte** (come prima): tetto di oggi, poi tetto della settimana. Conto illeggibile o rovinato → forte fermo (fail-closed, come prima).

## Al tetto

- **Con `GAS_SOLO_OPUS` acceso (default)** tutto va a Opus: Gas si ferma e lo dice. L'avviso dice quale tetto, quanto è stato usato, che i lavori importanti aspettano e non passano ai gratuiti, e quando il forte riparte («Riprende domani» o «Riprende il GG/MM», calcolato sul conto).
- **Con `GAS_SOLO_OPUS=0`** i lavori semplici vanno già oggi ai gratuiti (il forte non è nella loro cascata, quindi il tetto non li tocca). Quelli importanti (`/forte`, dati di clienti, seguiti a voce, `cervello: forte` di notte) si fermano con lo stesso avviso e aspettano.
- «Aspettano» vuol dire: il turno si ferma dichiarato e si riprova dopo la ripresa. **Non esiste una coda che li rilancia da sola**: costruirla è una fetta a parte, da decidere (vedi sotto).
- Il sottofondo non parte e il piano del sottofondo si salta anche col tetto della settimana (stesso margine del 10% usato per il giorno). Le riscritture del CRM si fermano con «tetto settimanale del cervello forte raggiunto».
- `gas doctor` mostra la riga nuova «conto della settimana» (OK, oppure WARN con la data di ripresa).

## Limiti dichiarati

- I dollari equivalenti sono una **misura indicativa**: il limite vero del piano non è in dollari. Il 23,00 $ viene dal vecchio 4,60 $ al giorno (= 20% di 23 $). Va tarato sull'uso reale (vedi decisioni).
- Come prima (V-1 bot #262), il controllo è fuori dal lucchetto: due processi in parallelo possono sforare di una chiamata ciascuno.
- Il conto non vede lo sviluppo: se lo sviluppo esaurisce il limite del piano, la CLI risponde con un errore di limite e Gas lo tratta come QUOTA, sempre senza ripiego sui gratuiti.
- Non fatto in questa fetta: la riflessione al tetto (roadmap R9) e una coda che rilancia da sola i lavori importanti.

## Decisioni per l'operatore

1. **Tetto della settimana** in dollari equivalenti (default prudente 23,00 $). Per tararlo: guardare per qualche giorno la riga «conto della settimana» del doctor accanto alla percentuale settimanale di `/status` sull'account di Gas, nei giorni senza sviluppo.
2. **Quota del giorno**: resta 20%? (variabile `GAS_CLAUDE_CLI_QUOTA_GIORNO`)
3. **Coda vera per i lavori importanti** al tetto (rilancio automatico alla ripresa): serve, o basta che Gas si fermi e dica quando riparte?

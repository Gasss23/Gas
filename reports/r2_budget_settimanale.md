# R2 — Budget settimanale del cervello forte (6 dicembre 2026)

> Fetta della sotto-chat di M1 sul ramo `claude/r2-budget-settimanale`. Chiude le tre voci ⏳ di `reports/roadmap.md` §R2: budget al 20% del limite settimanale al giorno, cosa succede al tetto, come Gas legge il limite residuo. Regole dell'abbonamento riverificate lo stesso giorno: `reports/r2_regole_abbonamento.md`.

## Disegno (il più semplice)

**Gas conta da solo il proprio consumo.** Il limite del piano letto da Anthropic (`/usage`, barra di stato, `rate_limit_event`) comprende anche lo sviluppo, che per decisione dell'operatore non deve contare né bloccare Gas; in più la lettura da programma è sperimentale e non funziona col token del server. Dettagli in `r2_regole_abbonamento.md`.

1. **Conto per giorno.** `.gas_claude_cli_uso.json` tiene un importo per giorno degli ultimi 7 giorni (`giorni`), più `giorno`/`usd` di oggi come prima: il codice vecchio lo **legge** ancora, ma se ci **scrive** cancella la storia della settimana (vedi Limiti). L'importo è il costo «come se fosse API» che la CLI riporta per ogni chiamata (`total_cost_usd`), come dal 24 ottobre. Ci finiscono solo le chiamate di Gas: chat, Telegram, voce, notte, sottofondo, riflessione, riscritture del CRM.
2. **Tetto della settimana**: `GAS_CLAUDE_CLI_TETTO_SETTIMANA_USD`, default **23,00 $** equivalenti. La settimana è **mobile**: oggi e i 6 giorni prima. Così nessun tratto di 7 giorni lo supera, qualunque sia il giorno in cui il piano azzera il suo limite.
3. **Tetto di oggi**: `GAS_CLAUDE_CLI_QUOTA_GIORNO` per cento del tetto della settimana, default **20%** (decisione dell'operatore) → 4,60 $, lo stesso valore di prima. `GAS_CLAUDE_CLI_TETTO_USD`, se è nel `.env`, resta un tetto in più: vale il più basso.
4. **Controllo prima di ogni chiamata al forte** (come prima): tetto di oggi, poi tetto della settimana. Conto illeggibile o rovinato → forte fermo (fail-closed, come prima).

## Al tetto

- **Con `GAS_SOLO_OPUS` acceso (default)** tutto va a Opus: Gas si ferma e lo dice. L'avviso dice quale tetto, quanto è stato usato, che i lavori importanti aspettano e non passano ai gratuiti, e quando il forte riparte («Riprende domani» o «Riprende il GG/MM», calcolato sul conto).
- **Con `GAS_SOLO_OPUS=0`** i lavori semplici vanno già oggi ai gratuiti (il forte non è nella loro cascata, quindi il tetto non li tocca). Quelli importanti (`/forte`, dati di clienti, seguiti a voce, `cervello: forte` di notte) si fermano con lo stesso avviso e aspettano.
- «Aspettano» vuol dire: il turno si ferma dichiarato e si riprova dopo la ripresa. **Non esiste una coda che li rilancia da sola**: l'operatore ha deciso di non farla per ora (decisione 3 sotto).
- Il sottofondo non parte e il piano del sottofondo si salta anche col tetto della settimana (stesso margine del 10% usato per il giorno). Le riscritture del CRM si fermano con «tetto settimanale del cervello forte raggiunto».
- `gas doctor` mostra la riga nuova «conto della settimana» (OK, oppure WARN con la data di ripresa).

## Limiti dichiarati

- I dollari equivalenti sono una **misura indicativa**: il limite vero del piano non è in dollari. Il 23,00 $ viene dal vecchio 4,60 $ al giorno (= 20% di 23 $). Va tarato sull'uso reale (vedi decisioni).
- Come prima (V-1 bot #262), il controllo è fuori dal lucchetto: due processi in parallelo possono sforare di una chiamata ciascuno.
- **Codice vecchio che scrive sul conto (R-921R2-1, BASSA)**: un processo partito prima del merge (bot Telegram, server voce, CRM `com.gas.crm`, sottofondo) gira ancora col `gas.py` vecchio finché non si riavvia, e alla prima chiamata al forte riscrive il conto nel formato di prima: resta solo oggi, la settimana si perde (il tetto di oggi regge). Lo stesso succede tornando indietro col codice. **Dopo il merge, sul Mac, riavviare bot, voce e CRM.**
- **20% × 7 giorni = 140% (R-921R2-4, BASSA)**: con i default, 5 giorni al tetto del giorno esauriscono la settimana; poi il forte resta fermo circa 2 giorni. Con `GAS_SOLO_OPUS` acceso (default) in quei giorni Gas non risponde a niente, e dice quando riparte.
- Il conto non vede lo sviluppo: se lo sviluppo esaurisce il limite del piano, la CLI risponde con un errore di limite e Gas lo tratta come QUOTA, sempre senza ripiego sui gratuiti.
- Non fatto in questa fetta: la riflessione al tetto (roadmap R9) e una coda che rilancia da sola i lavori importanti.

## Decisioni dell'operatore (6 dicembre, riportate da M1)

1. **Tetto della settimana: 23,00 $** equivalenti di default, modificabile con `GAS_CLAUDE_CLI_TETTO_SETTIMANA_USD`. Per ritararlo: guardare per qualche giorno la riga «conto della settimana» del doctor accanto alla percentuale settimanale di `/status` sull'account di Gas, nei giorni senza sviluppo.
2. **Quota del giorno: 20%** di default, modificabile con `GAS_CLAUDE_CLI_QUOTA_GIORNO`.
3. **Niente coda automatica per ora**: al tetto Gas si ferma e dice quando riparte.

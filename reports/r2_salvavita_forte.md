# R2 — Salvavita del cervello forte (6 dicembre 2026)

> Fetta della sotto-chat di M1, ramo `claude/r2-budget-settimanale`, PR #442. Regole dell'abbonamento riverificate lo stesso giorno: `reports/r2_regole_abbonamento.md`.
>
> **Decisione dell'operatore del 6 dicembre (via M1, sostituisce quella di poche ore prima):** niente budget settimanale né quota del 20%. Resta solo un **salvavita contro allucinazioni e loop**: in un giorno Gas non può consumare più del **25% del limite settimanale stimato**. Al superamento Gas si ferma, avvisa subito l'operatore su Telegram e dice che riparte il giorno dopo. Un solo numero via env.

## Come funziona

1. **Un solo numero**: `GAS_CLAUDE_CLI_TETTO_USD`, il tetto di oggi in dollari «come se fosse API». Default **5,75 $** = 25% della stima settimanale di 23,00 $. Se il `.env` lo imposta, vale quel numero, sia più alto sia più basso del default.
2. **Il conto** resta quello di prima, di un giorno solo (`.gas_claude_cli_uso.json`, `giorno` e `usd`). Ci finiscono solo le chiamate di Gas al forte: chat, Telegram, voce, notte, sottofondo, riflessione, riscritture del CRM. Lo sviluppo con Claude Code non entra. Conto illeggibile → forte fermo (fail-closed, come prima).
3. **Prima di ogni chiamata al forte** si controlla il conto di oggi. Raggiunto il tetto:
   - Gas si ferma. I lavori importanti aspettano e non passano mai ai modelli gratuiti. Con `GAS_SOLO_OPUS` acceso (default) Gas non risponde finché il forte non riparte, e lo dice.
   - Il messaggio nel turno dice quanto è stato usato, il tetto e «Riprende domani.» (con il tetto a zero: «Riprende quando GAS_CLAUDE_CLI_TETTO_USD torna sopra zero.»).
   - **Avviso subito su Telegram**, una volta sola al giorno: parte quando una chiamata fa superare il tetto (anche una riscrittura del CRM), oppure al primo stop di Gas (chat, Telegram, voce, notte, sottofondo, riflessione) se il tetto è stato abbassato nel `.env`. Il CRM, se trova il tetto già raggiunto senza averlo superato lui, si ferma senza avvisare (l'avviso parte al primo stop di Gas). Con il tetto a zero (forte spento dal `.env`) i messaggi non dicono «domani» ma «quando GAS_CLAUDE_CLI_TETTO_USD torna sopra zero». Il conto porta il segno `avvisato` col giorno, scritto sotto lucchetto prima dell'invio, così due processi non avvisano due volte. Se Telegram non risponde, l'avviso non si ritenta: resta il messaggio nel turno.
   - Il giorno dopo il conto riparte da zero.
4. `gas doctor` mostra «conto di oggi» con lo stesso tetto del kernel (prima il doctor aveva un suo 4,60 fisso).

## Come si è calcolata la stima del limite settimanale

- Anthropic non pubblica il limite settimanale del piano Max 5x in dollari. Le pagine ufficiali (rilette il 6 dicembre) dicono solo che c'è un limite settimanale, condiviso tra Claude e Claude Code.
- L'unico numero in dollari legato al piano sono i **crediti API inclusi nel Max: 100 $ al mese** (verifica del 23 ottobre, confermata il 6 dicembre). In una settimana: 100 $ × 12 mesi ÷ 52 settimane ≈ 23,08 $, arrotondato a **23,00 $**. Da questo numero nasceva già il tetto di prima (4,60 $ = 20% di 23).
- Salvavita: **25% di 23,00 $ = 5,75 $ al giorno**.
- È una **stima indicativa, non il limite vero del piano**: i crediti API sono un'altra cosa (la via A, non scelta) e il limite del piano non è in dollari. Va ritarata sull'uso reale.

**Come ritararla** (sull'account di Gas, in un giorno senza sviluppo): annotare la percentuale settimanale di `/status` prima e dopo un po' di lavoro di Gas, e quanto è salito il «conto di oggi» del doctor. Stima settimanale ≈ dollari saliti × 100 ÷ punti percentuali saliti. Poi `GAS_CLAUDE_CLI_TETTO_USD` = 25% di quella stima, nel `.env`.

## Il «dubbio aperto» sul limite residuo

Le letture ufficiali dell'uso del piano (`/usage` sperimentale, barra di stato, `rate_limit_event`) danno l'uso di **tutto l'account**, sviluppo compreso, e la prima non funziona col token del server (`reports/r2_regole_abbonamento.md`). Quindi Gas conta da solo il proprio consumo. Se lo sviluppo esaurisce il limite del piano, la CLI risponde con un errore di limite e Gas lo tratta come QUOTA, sempre senza ripiego sui gratuiti.

## Limiti dichiarati

- Il controllo è prima della chiamata e fuori dal lucchetto (V-1 bot #262, come prima): due processi in parallelo possono sforare di una chiamata ciascuno.
- Un solo tentativo di avviso al giorno: con Telegram giù l'operatore lo vede solo dal messaggio nel turno o dal doctor.
- Il default passa da 4,60 $ a 5,75 $ al giorno. Chi ha `GAS_CLAUDE_CLI_TETTO_USD` nel `.env` tiene il suo numero.
- Non fatto: una coda che rilancia da sola i lavori al tetto (non chiesta) e la riflessione al tetto (roadmap R9).

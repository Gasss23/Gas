# R2 — Regole d'uso dell'abbonamento Claude per Gas

## Riverifica del 6 dicembre 2026 (budget settimanale, sotto-chat di M1)

Pagine ufficiali rilette oggi prima di costruire il budget settimanale. Le frasi tra virgolette sono citazioni testuali.

**Esito: nessun cambiamento che tocchi la via B.** La decisione del 23 ottobre resta valida così com'è.

1. **`claude -p` col login dell'abbonamento: ancora permesso, consuma i limiti del piano.** Pagina «Use the Claude Agent SDK with your Claude plan» (data 30 ottobre 2026, aggiornamenti del 15 giugno e del 7 ottobre): «when you're signed in with your Claude plan, the Claude Agent SDK and `claude -p` still draw from your subscription limits».
2. **Uso automatico: ambiguità invariata.** Consumer Terms in vigore dall'8 ottobre 2025, sez. 3 punto 7: vietato accedere «through automated or non-human means, whether through a bot, script, or otherwise», salvo «via an Anthropic API Key or where we otherwise explicitly permit it». Le pagine di supporto non dicono se un agente su server col login dell'abbonamento sia permesso. Il rischio resta quello accettato dall'operatore il 23 ottobre.
3. **Limiti del piano.** Pagina «Use Claude Code with your Pro or Max plan» (30 ottobre 2026): «Pro and Max plans have a five-hour session limit and a weekly limit»; Max e Ultra hanno in più un limite settimanale separato per Fable; «These limits are shared across Claude and Claude Code». Nessun limite è espresso in dollari.
4. **Crediti API** (pagina 17154008): Max 100 $ al mese, Ultra 200 $. Con il login dell'abbonamento `claude -p` «draw from your plan's usage limits and don't use your API credits». Niente di nuovo per la via B.
5. **`ANTHROPIC_API_KEY`**: se c'è, Claude Code la usa al posto dell'abbonamento («resulting in API usage charges»). Gas già non la passa mai al figlio.

### Il «dubbio aperto»: come legge Gas il limite residuo

Rispetto al 23 ottobre la documentazione ufficiale di Claude Code (code.claude.com) ora descrive **tre modi** per leggere l'uso del piano:

- **`/usage` mandato come richiesta all'Agent SDK** → `usage_report.rate_limits.limits` (righe con `percent` e `resets_at`). Il tipo è dichiarato «experimental: its shape may change». Arriva solo se la sessione usa un login claude.ai con il tipo di piano riconosciuto o lo scope `user:profile`: «A `claude setup-token` token passed as `CLAUDE_CODE_OAUTH_TOKEN` doesn't qualify by default» (è proprio il login previsto per il server).
- **Barra di stato** (`rate_limits.seven_day.used_percentage`): solo nelle sessioni interattive, e solo dopo la prima risposta.
- **Evento `rate_limit_event`** nel flusso dell'SDK: «Emitted when the session encounters a rate limit», con `status` (`allowed`, `allowed_warning`, `rejected`) e talvolta `utilization`. Arriva solo vicino o al limite, non a ogni chiamata.

**Conclusione per Gas:** queste letture danno l'uso **di tutto l'account**, compreso lo sviluppo, mentre la decisione dell'operatore dice di misurare **solo il consumo di Gas** (roadmap R2, scelta A del 20 ottobre). In più la prima è sperimentale e non funziona col token del server, le altre due non servono a un programma che gira da solo. Quindi **Gas conta da solo il proprio consumo**: è il disegno costruito in questa fetta (vedi `reports/r2_budget_settimanale.md`). Il limite del piano resta l'ultima difesa: se lo raggiunge, la CLI risponde con un errore di limite e Gas lo tratta come QUOTA, senza ripiego sui gratuiti.

Fonti lette il 6 dicembre 2026:
- https://support.claude.com/en/articles/15036540-use-the-claude-agent-sdk-with-your-claude-plan
- https://support.claude.com/en/articles/11145838-use-claude-code-with-your-pro-or-max-plan
- https://support.claude.com/en/articles/17154008
- https://www.anthropic.com/legal/consumer-terms
- https://code.claude.com/docs/en/agent-sdk/typescript (`SDKUsageReport`, `SDKRateLimitEvent`)
- https://code.claude.com/docs/en/statusline (campo `rate_limits`)

---

## Verifica del 23 ottobre 2026

> Verifica chiesta dalla roadmap (R2: «riverificare sulla pagina ufficiale prima di costruire»). Fatta dalla chat Motore il 23 ottobre 2026 leggendo le pagine ufficiali. Le frasi tra virgolette sono citazioni testuali.

## Fonti lette
- https://support.claude.com/en/articles/15036540-use-the-claude-agent-sdk-with-your-claude-plan (aggiornamenti del 15 giugno e del 7 ottobre 2026)
- https://support.claude.com/en/articles/17154008 (crediti API mensili inclusi nei piani)
- https://support.claude.com/en/articles/11145838-use-claude-code-with-your-pro-or-max-plan
- https://www.anthropic.com/legal/consumer-terms (in vigore dall'8 ottobre 2025)

## Cosa dicono
1. **Login dell'abbonamento (OAuth) con `claude -p` / Agent SDK**: permesso nei limiti del piano. «You can still use the Claude Agent SDK, `claude -p`, and third-party apps with your subscription limits.» I limiti sono la finestra di 5 ore e quello settimanale, condivisi con Claude e Claude Code.
2. **Ma per l'uso automatico c'è un'ambiguità**: le Consumer Terms (sez. 3, punto 7) vietano di accedere ai servizi «through automated or non-human means, whether through a bot, script, or otherwise», salvo «via an Anthropic API Key or where we otherwise explicitly permit it». Le pagine di supporto non dicono chiaramente se un agente che gira da solo su un server con il login dell'abbonamento sia «explicitly permitted».
3. **Crediti API inclusi nel Max 5x: 100 $ al mese** (Max 20x: 200 $). Coprono la Messages API, Managed Agents e l'Agent SDK, ma `claude -p` e SDK solo «when you run them yourself with an API key from your linked Claude Console organization». Con il login dell'abbonamento invece si consumano i limiti del piano, non i crediti. I crediti non si accumulano tra un mese e l'altro; finiti i crediti, le richieste si fermano fino al mese dopo e «Usage is never charged to your Claude plan». Per attivarli serve collegare un'organizzazione della Console (una sola, dopo 7 giorni sul piano).
4. **Attenzione tecnica**: se nel sistema c'è `ANTHROPIC_API_KEY`, Claude Code usa la chiave e non l'abbonamento.
5. Il consumo residuo dell'abbonamento si vede con `/status` (interattivo); non c'è un modo documentato per leggerlo da un programma.

## Conseguenza per R2 (proposta della chat Motore, decide l'operatore)
- **Via A — API key con i 100 $ al mese inclusi nel Max (consigliata, ma riapre la decisione del 19 ottobre)**: è la strada esplicitamente permessa per l'uso automatico (API key → Commercial Terms). Il consumo di Gas è separato dall'abbonamento che usi tu con Claude Code (non tocca i tuoi limiti), ha un tetto naturale (100 $ al mese, poi si ferma, mai addebiti in più) e si misura dai token di ogni risposta, che Gas già registra. Il tetto del 20% al giorno diventa circa 4,60 $ al giorno (100 $ al mese ≈ 23 $ a settimana, il 20% ≈ 4,60 $; correzione del 23 ottobre: 3,30 $ era solo 100 $ diviso 30 giorni), oppure un tetto giornaliero a scelta.
- **Via B — `claude -p` col login dell'abbonamento**: usa i limiti del piano (5 ore + settimanale) che condividi con lo sviluppo, il consumo residuo non si legge da programma, e l'uso automatico su server è ambiguo per le Consumer Terms. Sconsigliata finché Anthropic non lo chiarisce.
- **Nota onesta (correzione del bot #254)**: i crediti da 100 $ erano già noti e documentati dall'11 ottobre (`reports/proposta_cervello_forte.md`), e il 19 ottobre l'operatore ha scelto di non usarli (roadmap R2: «riserva a crediti rifiutata»). Il fatto nuovo NON sono i crediti: è l'ambiguità delle Consumer Terms §3.7 sull'uso automatico col login dell'abbonamento, emersa in questa verifica. La via A quindi **riapre** la decisione del 19 ottobre per questo motivo; se l'operatore conferma la via B, si costruisce la via B accettando il rischio dichiarato.

## Da decidere (operatore)
1. Via A o via B.
2. Se via A: collegare l'organizzazione Console al piano Max (impostazioni dell'account claude.ai), creare una API key dedicata a Gas e metterla nel `.env` del Mac (`ANTHROPIC_API_KEY` solo nel `.env` di Gas, non nel profilo della shell, altrimenti anche Claude Code la userebbe al posto dell'abbonamento).

**Decisione dell'operatore (23 ottobre): via B** («mergia 254, via B»): `claude -p` col login dell'abbonamento Max di Gas, rischio §3.7 accettato. La via A resta documentata qui come alternativa.

**Nota sul tetto nella via B (correzione V-3 della verifica esterna #256)**: i 4,60 $ al giorno nascono dai 100 $ al mese di crediti API, che valgono SOLO per la via A. Con la via B (login dell'abbonamento) i crediti non c'entrano e il limite del piano non è in dollari. Gas misura l'uso col costo «come se fosse API» che la CLI riporta per ogni chiamata (`total_cost_usd`) e si ferma a `GAS_CLAUDE_CLI_TETTO_USD` (default 4,60) al giorno: è una misura indicativa del 20% deciso dall'operatore, da ritarare guardando l'uso reale del piano.

## Accensione sul Mac (fetta di accensione, 25 ottobre)

1. Login dell'abbonamento Max di Gas: in `~/Gas` lancia `claude`, scrivi `/login`, scegli «Claude account with subscription», esci con `/exit`. Se scade, Gas dice «login dell'abbonamento scaduto, mancante o non valido»: si rifà uguale.
2. Prova del login (R-496-3): deve stampare `ok` e un numero (comando in `reports/stato_progetto.md`, RIPARTENZA).
3. Nel `.env` di Gas: `GAS_CLAUDE_CLI=1`. Tetti facoltativi (dal 6 dicembre, `reports/r2_budget_settimanale.md`): `GAS_CLAUDE_CLI_TETTO_SETTIMANA_USD` (default 23.00) e `GAS_CLAUDE_CLI_QUOTA_GIORNO` (default 20, per cento della settimana → 4.60 al giorno); il vecchio `GAS_CLAUDE_CLI_TETTO_USD`, se c'è, vale come tetto di oggi in più (conta il più basso). NESSUNA `ANTHROPIC_API_KEY` nel `.env` (comunque non arriva a `claude`).
4. `python3 gas.py doctor` → «Cervello forte: comando claude presente, conto di oggi».
5. Uso: `/forte <richiesta>` nel terminale di Gas, su Telegram e nella voce (testo o trascrizione) (un prefisso scritto male, es. «/frote», non si riconosce e va come testo normale: scrivilo esatto); di notte `cervello: forte` nel compito del catalogo (`~/.gas_notte.yaml`; qualunque chiave diversa da `nome`, `prompt`, `attivo`, `cervello` — es. `cervelo` o `brain` — fa saltare il compito, con l'avviso nel report del mattino). Senza richiesta esplicita il forte non si usa mai.

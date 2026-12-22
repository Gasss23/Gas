# Ultimo report — 2026-12-22 — ricerca sul web per Gas: proposta e fette 1-2 (PR #547)

## DECISIONI UMANE RICHIESTE

1. Merge della PR #547: fetta di sicurezza (cancello, contaminazione, firma). Prima del merge serve il secondo passaggio indipendente di M1, poi la regola di merge di CLAUDE.md §10.
2. Motore di ricerca (operatore): Brave Search API (proposto) o Tavily. Le pagine ufficiali non si aprono dal container: prezzo e termini vanno controllati sulle pagine elencate in `reports/proposta_ricerca_web.md` prima di creare l'account.
3. Chiave `GAS_BRAVE_API_KEY` nel `.env` di Gas sul Mac: è un segreto, la crea e la mette l'operatore (o M1 col suo sì). Senza chiave lo strumento risponde «ricerca web non configurata» e il resto funziona.

## Esito

- **Proposta** (`reports/proposta_ricerca_web.md`): `FATTA`. Confronto (a) WebSearch/WebFetch dentro `claude -p` contro (b) strumenti di Gas; scelta (b): con (a) il kernel non vede la lettura del web, quindi dopo non scatta la firma per le azioni verso l'esterno.
- **Fetta 1 — `modules/web/cerca.py`** (commit 1fc2b5d): `FATTA`. `cerca_web` su Brave Search API: host fisso, https verificato, solo GET, niente proxy d'ambiente; filtro dei dati personali nella query; tetti fissi (10 s, 1 MB anche decompresso, 8 risultati); esito dentro i marcatori NON FIDATO con codice casuale, imitazioni dei marcatori tolte; mai eccezioni. 38 test zero rete. Review #1071 e #1072-WEB: APPROVATO CON RISERVE.
- **Fetta 2 — aggancio in `gas.py` e nel cancello**: `FATTA`. `cerca_web(query)` e `leggi_pagina(url)` offerti al modello; nel cancello UNCERTAIN con argomenti stretti e in `UNTRUSTED_INPUT_TOOLS`; a turno contaminato `leggi_pagina` libero solo su un indirizzo identico a un risultato di `cerca_web` dello stesso turno; esito sotto il tetto con la chiusura NON FIDATO sempre in fondo; diario con sola lunghezza della query e host; letture del web fuori dal pin. Round-trip §7: blocco TWEB (a-k) in `tests/test_unit_kernel.py`, suite 1456 PASS, 0 FAIL. Review #1073-WEB: APPROVATO CON RISERVE (una MEDIA, R-1073WEB-1, corretta prima del commit); verdetto sul secondo giro nell'handoff.
- **Fetta 3 — chiave sul Mac**: `DEFERITA` — aspetta le decisioni 2 e 3.

## Anomalie

- `tests/test_unit_web_browser.py::test_testo_scritto_dal_javascript` fallisce in questo container perché bwrap non funziona qui (log: «bwrap non funziona, il browser resta spento»). Non tocca questa PR; in CI gira su ubuntu-24.04.
- Le pagine ufficiali di Brave non si raggiungono dal container (rete limitata): i dati su prezzi e termini vengono da ricerche web, da confermare.

# Ultimo report — 2026-12-26 — comandi sul Mac, fetta 2b: rete filtrata per elenco (PR #560)

## DECISIONI UMANE RICHIESTE

1. Merge della PR #560, dopo la #544 su cui è costruita. Fetta di sicurezza che tocca `scripts/`: `verifica-bot` sarà neutral, quindi decide l'operatore (CLAUDE.md §10), dopo il secondo passaggio di M1.
2. Conferma dell'elenco dei siti che Gas può raggiungere dalla gabbia (`reports/proposta_comandi_mac.md` §8, «elenco proposto dalla fetta 2b»).
3. Sul Mac: `scripts/gabbia/installa.sh` va lanciato solo dopo il merge di questa PR, così la password dell'amministratore serve una volta sola. Lo esegue M1.

## Esito

- **Rete filtrata per elenco** (decisione 3 dell'operatore, V-1 del bot sulla #534): `FATTA`.
  - Il proxy che c'era ha una modalità «solo elenco» con tetti suoi. Lascia passare solo nomi esatti, solo in https; un sito fuori elenco è rifiutato prima del DNS.
  - In più controlla il nome chiesto dentro il tunnel (SNI). Senza questo controllo un sito dell'elenco ospitato su una rete condivisa aprirebbe la strada a qualunque altro sito dello stesso fornitore.
  - Il profilo Seatbelt apre solo la porta del proxy, 47821 su questo computer.
  - Prova vera nel cloud: `curl`, `pip download` e `git clone` passano; `example.com` riceve 403; il tunnel con un nome diverso viene chiuso.
- **S-2** (secondo passaggio di M1 sulla #544): `FATTA`. La regola sudo permette solo il lanciatore di root, che scrive lui profilo, parametri, ambiente e cartella di partenza.
- **S-3..S-6**: `GIÀ CHIUSE` in d18f8819 (#544).
- **Turno della gabbia**: `FATTA`. La sonda prende la porta del proxy prima di tutto; se è occupata non lancia niente, nemmeno il kill.
- **Note basse sulla sonda** lasciate aperte dalla #544: `FATTE`.
  - Tempo massimo complessivo (80 s con la pulizia, sotto i 120 s di `stato_gas`), con un tempo massimo che vale anche per `sudo`.
  - Resti di una sonda interrotta tolti dalla successiva; mai le copie di lavoro.
  - Controlli positivi per `ln` e per il volume dati; cartella di partenza; gruppi vietati per `_gasprove`.
  - `/private/var/folders` vietata; riferimento accanto al codice, non nella cartella da cui si lancia il doctor.
- **LEGGIMI**: `FATTA`. C'è una prova del profilo senza password, da lanciare prima di installare.
- **Fetta 3** (`claude -p` nella copia): `DEFERITA — prossima fetta, in preparazione`.

Review: 
- #1101-G: APPROVATO CON RISERVE, sei basse e una cosmetica. Prima del commit ne ho chiuse cinque; una (kill di un `sudo` appeso) è dichiarata nel codice; la cosmetica è chiusa in gran parte.
- #1102-G, sullo stesso commit dopo le correzioni: APPROVATO CON RISERVE. Una bassa (motivo sbagliato della sonda a tempo scaduto) e una cosmetica (test mancanti), da chiudere nella fetta 3; nello stato.

Test:
- `tests/test_unit_gabbia.py`: 101 passed, 2 skipped (shellcheck assente; un test salta da root). Prima: 64 passed, 2 skipped.
- `tests/test_unit_web_proxy.py`: 106 passed. Prima: 72.
- Kernel: 1445 PASS, 0 FAIL.
- gabbia + web_proxy + web_leggi + manutenzione + handoff_check + dotenv: 823 passed, 3 skipped.

## Anomalie

- La #544, su cui questa PR è costruita, è ferma: il bot ha bocciato la head 0b604d82 per una MEDIA su `reports/stato_progetto.md`, unito male nel riallineamento a main. La versione corretta è pronta. Finché la #544 non è mergiata, la #560 resta in bozza e senza etichetta `verifica`; poi va riallineata a main e questi report rigenerati.
- Il comportamento su macOS non si può provare da qui: lo dirà la sonda del doctor dopo l'installazione.
- Da questa sessione non riesco a scrivere a M1: il sistema blocca i messaggi verso una sessione collegata al Mac. Gli aggiornamenti passano dall'operatore.

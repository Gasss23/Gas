# Ultimo report — 2026-12-21 — gabbia dei comandi sul Mac, fetta 2a (PR #544)

## DECISIONI UMANE RICHIESTE

1. Merge della PR #544. È una fetta di sicurezza (sandbox, permessi, sudo): serve il secondo passaggio di M1. Tocca `.github/workflows/ci.yml`, quindi `verifica-bot` sarà neutral e il merge lo decide l'operatore (CLAUDE.md §10).
2. Dopo il merge, l'installazione sul Mac la esegue M1 via Remote Control. Serve una volta la password dell'amministratore, che M1 chiede all'operatore. I passi sono in `scripts/gabbia/LEGGIMI.md`.

## Esito

- **Fetta 2a — gabbia, sonda, installatore** (decisioni dell'operatore del 20-12, §8 della proposta): `FATTA`.
  - `modules/gabbia`:
    - argv della gabbia con `sudo -k -n`, solo programmi indicati da un percorso assoluto;
    - copia con id casuale, chiusa e passata al gruppo solo alla fine;
    - sonda vera fail-closed.
  - `scripts/gabbia/`: profilo Seatbelt, installatore con regola sudo stretta controllata da `visudo`, LEGGIMI coi passi per M1.
  - `gas.py`: riga «Gabbia Mac» nel doctor, mai FAIL.
  - Test nuovi nella CI; `scripts/gabbia/` nel perimetro di review.
  - Nessun comando offerto al modello.
- **Requisiti portati nella proposta** (richiesta di M1, note del bot su 5e265df0):
  - il token GitHub di Gas lo usa solo il kernel, fuori dalla gabbia, e il kernel applica il diff in un suo clone (fetta 5);
  - tre frasi corrette (STOP tolto solo dal kernel su `/sblocca`, rete del clone, descrizione della PR già mergiata).
- **Scelta del passaggio della copia**: gruppo condiviso, senza un terzo permesso sudo.
- **Fetta 2b** (proxy «solo elenco», rete filtrata): `DEFERITA — fetta a parte, dopo questa`.

Review:
- #1071: APPROVATO CON RISERVE. Due riserve medie, chiuse nella PR: opzioni di `sandbox-exec` iniettabili dal primo argomento; utente sbagliato o sudo ricordato.
- #1072 e #1073: APPROVATO CON RISERVE. Restano basse R-1073-1, R-1073-2 e il resto di R-1072-3, e cosmetica R-1073-3; nello stato.

Test:
- `tests/test_unit_gabbia.py`: 42 passed, 2 skipped (shellcheck assente; un test salta da root).
- Kernel: 1445 PASS, 0 FAIL.
- dotenv + manutenzione + handoff_check: 114 passed.

## Verdetti dopo la PR

- Bot su bd46f09a: neutral (tocca la macchina del bot), APPROVATO CON RISERVE. V-1 bassa: il doctor da `stato_gas` lancia la sonda, che ha bisogno di un tempo massimo. V-2 bassa: `TMPDIR`. V-3 cosmetica: LEGGIMI.
- Verifica esterna (issuecomment-7899041952): APPROVATO CON RISERVE. V-1 bassa: prova del collegamento fisico senza controllo positivo di `ln`. V-2 bassa: residuo del `*` sudo. V-3 cosmetica: LEGGIMI.
- Tutte nello stato, da chiudere prima della fetta 3.

## Anomalie

- Da questa sessione non riesco a scrivere a M1: è collegata al Mac e il sistema blocca i messaggi. Gli aggiornamenti passano dall'operatore.

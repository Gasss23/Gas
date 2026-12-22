# Ultimo report — 2026-12-22 — gabbia dei comandi sul Mac, fetta 2a (PR #544): correzioni del secondo passaggio di M1

## DECISIONI UMANE RICHIESTE

1. Merge della PR #544. Il secondo passaggio di M1 (22-12) è APPROVATO CON RISERVE e la sua MEDIA S-1 è chiusa. La PR tocca `.github/workflows/ci.yml`, quindi `verifica-bot` è neutral e il merge lo decide l'operatore (CLAUDE.md §10): il «mergia» lo chiede M1.
2. Dopo il merge, l'installazione sul Mac la esegue M1 via Remote Control. Serve una volta la password dell'amministratore, che M1 chiede all'operatore. I passi sono in `scripts/gabbia/LEGGIMI.md`.

## Esito

- **S-1 MEDIA** (la sonda dava OK con un profilo installato vecchio): `FATTA`. `profilo_allineato` confronta lo SHA-256 del profilo installato con `scripts/gabbia/gabbia.sb`. Se sono diversi, la sonda non parte e il doctor dà FAIL: «da ~/Gas aggiornato a main rilancia installa.sh». Gli altri difetti della gabbia restano WARN.
- **S-3** (stdin e ambiente ereditati): `FATTA`. I comandi partono con stdin chiuso e col solo `PATH`. Dentro la gabbia, `env -i` mette `PATH`, e `HOME` e `TMPDIR` nella cartella temporanea della copia. Un programma con «=» nel nome è rifiutato.
- **S-4** (`kill -9 -1` non verificato): `FATTA`. La sonda lascia nella gabbia un processo staccato che ignora SIGHUP. Controlla che sia vivo, lancia il kill e pretende che muoia entro 3 s.
- **S-5** (deny mancanti): `FATTA`. Aggiunti `/System/Volumes/Data/Volumes` e `/private/var/tmp`, nelle due forme. Chiude anche R-1073-2.
- **S-6** (installatore): `FATTA`.
  - Un gruppo o un utente esistente si usa solo col segno «Gas gabbia» e un id fra 400 e 499: con `GAS_GABBIA_GRUPPO=admin` si ferma.
  - Il segno si scrive subito dopo il record; gli attributi da account di servizio si riscrivono a ogni giro, così un'installazione interrotta si completa rilanciando.
  - Nuovi test comportamentali con `dscl` e `dseditgroup` finti.
- **S-7 cosmetica**: `FATTA`. Test delle civette una per una, compresa la sola forma dati (chiude R-1073-1); curl con `--noproxy`.
- **Nota del bot su 481f35f4** (`.tmp` lasciata se la gabbia non parte): `FATTA`. Il kernel prova sempre `rmdir` di `.tmp`.
- **LEGGIMI**: `FATTA`. Contiene il passo «dopo un pull che cambia gabbia.sb», l'elenco intero delle prove e la rimozione della cartella del profilo.
- **S-2** (la regola sudo non blocca `-f` e `-D`): `DEFERITA` come requisito della fetta 2b, perché serve un programma di root chiamato dalla regola sudo; è nello stato.

Review:
- #1074: APPROVATO CON RISERVE. Due basse e due cosmetiche, chiuse nello stesso commit:
  - test di `_processo_vivo` e del controllo positivo;
  - `stat` finto;
  - ordine sleep→kill;
  - testo del FAIL.
- #1075: APPROVATO CON RISERVE. Nessuna riserva nuova; restano tre basse ereditate, nello stato:
  - tempo della sonda sotto i 120 s quando la lancia `stato_gas`;
  - controllo positivo di `ln`;
  - `_gasprove` in `staff`.

Test:
- `tests/test_unit_gabbia.py`: 64 passed, 2 skipped. Saltano: shellcheck, perché è assente, e un test, perché il container gira da root.
- Kernel: 1445 PASS, 0 FAIL.
- gabbia + manutenzione + handoff_check + dotenv: 178 passed, 2 skipped.

## Anomalie

- Da questa sessione non riesco ancora a scrivere a M1: il sistema blocca i messaggi verso una sessione collegata al Mac. Gli aggiornamenti passano dall'operatore.

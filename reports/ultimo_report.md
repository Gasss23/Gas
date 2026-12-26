# Ultimo report — 2026-12-22 — gabbia dei comandi sul Mac, fetta 2a (PR #544): correzioni del secondo passaggio di M1 e merge di main

## DECISIONI UMANE RICHIESTE

1. Merge della PR #544. Il secondo passaggio di M1 (22-12) è APPROVATO CON RISERVE e la sua MEDIA S-1 è chiusa. La PR tocca `.github/workflows/ci.yml`, quindi `verifica-bot` è neutral e il merge lo decide l'operatore (CLAUDE.md §10). M1 riferisce il 22-12 che l'operatore ha già detto «mergia quando è verde»: la mergia M1.
2. L'installazione sul Mac va fatta solo dopo il merge della #560 (fetta 2b), che cambia profilo e regola sudo. La esegue M1 via Remote Control. Serve una volta la password dell'amministratore, che M1 chiede all'operatore. I passi sono in `scripts/gabbia/LEGGIMI.md`.

## Esito

- **Merge di main (#543, #545, #546), chiesto da M1**: `FATTA` in 6284db32. Conflitti solo nei report e nella memoria del revisore. Nello stato, #534, #543, #545 e #546 sono passate fra le mergiate, con le loro riserve.
- **Secondo merge di main (#549, solo documenti)**: `FATTA` in 8c644853, perché la #549 è entrata mentre i controlli giravano. Nessun file del perimetro di review, quindi nessuna review.
- **Correzione del 26-12**: `FATTA`. Nel riallineamento a main dopo la #557 `reports/stato_progetto.md` era unito male e il bot ha bocciato 0b604d82 per questa MEDIA. Il file è rifatto da main più le sole righe della #544. Il codice non cambia.

Secondo passaggio di M1 (le correzioni sono nel commit d18f8819):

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
- #1085 (merge di main): APPROVATO CON RISERVE. Una bassa e una cosmetica sullo stato, corrette in questo commit.

Verdetti su 64c0cae1, prima del merge di main:
- bot: neutral, APPROVATO CON RISERVE. V-1 bassa (descrizione della PR, corretta) e V-2 bassa (`/private/var/folders` leggibile, requisito della fetta 2b);
- verifica esterna (issuecomment-7950600330): APPROVATO CON RISERVE, solo basse e cosmetiche.

Bot su 078e3c34 (pullrequestreview-6466043933): neutral, APPROVATO CON RISERVE. V-1 bassa: il doctor lanciato fuori da `~/Gas` dà FAIL col consiglio sbagliato; requisito della fetta 2b, nello stato. CI su 078e3c34 verde.

Test:
- `tests/test_unit_gabbia.py`: 64 passed, 2 skipped. Saltano: shellcheck, perché è assente, e un test, perché il container gira da root.
- Kernel: 1445 PASS, 0 FAIL.
- gabbia + manutenzione + handoff_check + dotenv: 178 passed, 2 skipped.
- Sull'albero del merge: kernel 1445 PASS, 0 FAIL; sei suite, compresa la voce, 723 passed, 2 skipped.

## Anomalie

- Da questa sessione non riesco ancora a scrivere a M1: il sistema blocca i messaggi verso una sessione collegata al Mac. Gli aggiornamenti passano dall'operatore.

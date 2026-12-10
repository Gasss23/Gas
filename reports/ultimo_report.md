# Ultimo report — 2026-12-10 — PR #452 (R4 backup cifrato): seconda verifica di sicurezza e correzione del ripristino

## DECISIONI UMANE RICHIESTE

1. **Merge della PR #452** (https://github.com/Gasss23/Gas/pull/452): spetta all'operatore. Le review di questa sessione sono APPROVATO CON RISERVE, e la PR tocca `ci.yml`, quindi il bot dà `neutral`. Prima del merge servono CI verde, il bot e la verifica esterna sulla nuova testa.
2. **Sul Mac, una volta** (guida `reports/setup_backup_cifrato.md`, invariata in questo):
   - scegli una password solo ASCII e diversa dalle altre;
   - salvala nel gestore e nel Portachiavi;
   - fai il primo `python gas.py backup cifrato`;
   - fai la **prova obbligatoria**: doppio clic sul `.dmg` con la password del gestore.
3. Il timer resta spento: si accende solo se lo decidi.

## Esito per fetta

- **Secondo passaggio di sicurezza nella chat claude.ai** (richiesto dall'operatore) — FATTA. Chat «Revisione di sicurezza PR 452» nel progetto «Gas — Agente Autonomo». Verdetto: PR sicura, una correzione consigliata prima del merge.
  - **MEDIA**: il ripristino non controllava che l'immagine fosse cifrata.
  - **BASSA**: il ripristino seguiva i collegamenti simbolici dentro l'immagine.
  - **BASSA**: dopo un'interruzione brusca restano copie in chiaro nella cartella temporanea (già scritto nei Limiti della guida).
  - **Nota**: la cartella di ripristino non va messa in iCloud.
- **Correzione del ripristino** (via dell'operatore: «Sì, correggi») — FATTA in `2fef2df5`, review #933-R4 e #934-R4 APPROVATO CON RISERVE.
  - Prova con `hdiutil` vero sul Mac: un'immagine NON cifrata si apre con qualunque password. Il finding MEDIA era reale.
  - Il ripristino copia l'immagine in una cartella temporanea privata (0700). Su QUELLA copia chiede `hdiutil isencrypted` e la monta solo se risponde «encrypted: YES». Così nessuno può scambiare il file in iCloud tra il controllo e il montaggio: il revisore l'aveva dimostrato possibile (R-933R4-1).
  - Una copia con collegamenti simbolici al posto dei file viene rifiutata tutta, prima di creare la cartella (R-933R4-2).
  - Guida (`reports/setup_backup_cifrato.md`):
    - ripristino mai dentro iCloud, Scrivania o Documenti;
    - doppio clic che non chiede la password = copia sostituita;
    - con collegamenti in una copia: cambiare le chiavi del `.env` e la password dell'ID Apple, considerare esposti memoria e dati dei clienti, password nuova e backup nuovo (R-934R4-1, commit `396c73f9`, solo documento).
- **Merge di origin/main (564788b8: #440, #450) nel ramo** — FATTA. La PR era in conflitto. Il conflitto era solo nei report e nella memoria del revisore, risolto con la regola 3 di `reports/lavoro_parallelo.md`. Review del merge nell'handoff §4.
- **Fette R4 delle sessioni precedenti** (backup, ripristino, test, guida, riserve del bot): già FATTE, dettaglio nell'handoff §1.

## Test

- `tests/test_unit_backup_cifrato.py`: da 24 a 30 passed. I test nuovi falliscono sul codice di prima: 6 failed sul codice originale, 3 sulla prima correzione.
- Prova end-to-end con `hdiutil` vero, `security` finto e password di prova (Portachiavi non toccato):
  - immagine in chiaro → rifiutata;
  - immagine cifrata con `.env` collegamento a `/etc/hosts` → rifiutata;
  - file scambiato con uno in chiaro durante la lettura della password → ripristinata la copia vera;
  - copia vera → ripristinata;
  - nessun montaggio rimasto.
- Kernel e suite completa: numeri nell'handoff §5.

## Anomalie

- Il browser integrato dell'app non aveva l'accesso a claude.ai: l'operatore ha fatto il login nel pannello.
- Il primo giro della suite completa sul Mac ha dato 123 failed su 5146. Causa e dettaglio nell'handoff §5.

# Ultimo report — 2026-12-04 — Minimo di 12 caratteri per token e password della scheda

## Esito

Fatto come hai deciso: il token della dashboard e la password della scheda ora bastano di **12 caratteri**. PR aperta, da mergiare al tuo «mergia».

## Cosa ho fatto

1. `TOKEN_MIN` (dashboard) e `PASSWORD_MIN` (scheda) da 16 a 12; la password della scheda resta diversa da quella delle copie cifrate.
2. Test sul confine: 11 caratteri rifiutati, 12 accettati. Test CRM: 226 passed.
3. Guida e registro delle decisioni aggiornati (decisione 23, col rischio che hai accettato per il PDF).
4. Review #921-CRM: APPROVATO CON RISERVE, solo sui documenti, sistemati.

## Perché non entravi

Nel `.env` il token era di 13 caratteri: `installa.sh` si fermava al controllo, il CRM restava col token vecchio («token errato») e l'icona non veniva messa. Con il minimo a 12, il tuo token va bene.

## Cosa devi fare tu

1. Scrivermi «mergia».
2. Dopo il merge, sul Mac: `cd ~/Gas && git pull && source .venv/bin/activate && bash scripts/crm/installa.sh`. Il CRM riparte col tuo token e mette l'icona.
3. Entra nella dashboard col tuo token.

## Cosa NON ho fatto da solo

- Non ho provato sul Mac: non è collegato a questa sessione.

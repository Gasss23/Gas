# Ultimo report — 2026-12-02 — Immagine del CRM sull'icona (Scrivania e telefono)

## Esito

Fatto: il CRM ha la sua immagine (il cerchio azzurro-viola su fondo scuro della dashboard) sull'icona «CRM Gas» della Scrivania e sull'icona del telefono. PR aperta, da mergiare al tuo «mergia». Non provato su Mac e iPhone.

## Cosa ho fatto

1. **Immagini** generate dal simbolo che il CRM usa già: `scripts/crm/icona_crm.png` (1024×1024) per il Mac, `modules/crm/web/apple-touch-icon.png` (180×180) per l'iPhone.
2. **Mac:** `installa.sh` mette l'immagine sul collegamento «CRM Gas» della Scrivania. Se macOS non la accetta, avvisa e continua (l'icona resta grigia, il CRM funziona).
3. **iPhone:** la dashboard dichiara l'icona per «Aggiungi alla schermata Home», col nome «CRM Gas».
4. **Guida:** paragrafo sull'icona, con il modo manuale se sul Mac resta grigia.
5. Review #919-CRM e #920-CRM: APPROVATO CON RISERVE, solo sui test. Test CRM: 226 passed.

## Cosa devi fare tu

1. Scrivermi «mergia» per la PR.
2. Dopo il merge, sul Mac: `cd ~/Gas && git pull && source .venv/bin/activate && bash scripts/crm/installa.sh`.
3. Sull'iPhone: se avevi già aggiunto la dashboard alla schermata Home, toglila e aggiungila di nuovo.

## Cosa NON ho fatto da solo

- Non ho provato su Mac e iPhone. Riserve in `reports/handoff.md` §7.

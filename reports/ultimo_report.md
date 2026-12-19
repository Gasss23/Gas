# Ultimo report — 2026-12-19 — decisione 29 (WhatsApp in autonomia) e proposta di flusso e testi di upsell; stato dopo la #536 (chat CRM, solo documenti)

## DECISIONI UMANE RICHIESTE

1. **Rivedere `reports/crm/proposta_whatsapp_upsell.md`**: i tre testi di upsell, la partenza con i link pronti (canale A) dentro il flusso nuovo, e chi verifica la politica di WhatsApp Business per l'API (canale B).
2. **Blocco da verificare per l'invio davvero automatico**: secondo una guida di terzi, la politica di WhatsApp Business esclude dall'API le attività di trading; la pagina ufficiale da questa sessione non si apre. Se vale, l'invio automatico ufficiale non si può fare.
3. **Profili di altri due collaboratori** ancora nel repo pubblico (V-1 BASSA del bot sulla #536): toglierli come quelli di Luca, sì o no.
4. **Repo privato o no** e **chi corregge i bug delle altre zone**: restano come nel report precedente.

## Esito

- **#536 mergiata** (6d068b82, merge autonomo esteso: bot success con una sola BASSA, CI verde, token non admin, nessun conflitto): `FATTA`.
- **Decisione 29 registrata** in `reports/crm/decisioni.md` (messaggi WhatsApp mandati da Gas o dal CRM con un solo «sì» dell'operatore sulla lista): `FATTA`.
- **Proposta di flusso e tre testi di upsell** in `reports/crm/proposta_whatsapp_upsell.md`, domanda 3 in `domande.md`: `FATTA` (da rivedere insieme; niente costruito).
- **Note del bot sulla #537 su ab52dc3e corrette** (V-1 BASSA: servizio nuovo presentato come distinto, costi e rischi nominati nei testi 1 e 2; V-2 COSMETICA): `FATTA`.
- **Note del bot sulla #537 su e030008c corrette** (V-1 BASSA: tolta la frase del testo 1 che faceva leva su un timore; V-2, V-3 COSMETICHE): `FATTA`.
- **Note del bot sulla #537 su bbbac12f corrette** (V-1, V-2 BASSE, V-3 COSMETICA: approvazione anche dei modelli già esistenti, riprova sociale tolta dal testo 1 finché il CRM non la prova, nota sul rischio solo se configurata): `FATTA`.
- **Note del bot sulla #537 su 4051f511 corrette** (V-1 e V-2 BASSE, V-3 COSMETICA: testi riscritti da Opus o corretti a mano per intero nella lista, conteggio dei profili, regole nuove distinte da quelle vigenti, rimandi nelle decisioni 7 e 16): `FATTA`.
- **Stato**: #535 e #536 in «Su main», V-1 della #536 nelle riserve, voce 8 dei prossimi passi; nota 9 dell'analisi dei bug aggiornata: `FATTA`.

Review: nessun file del perimetro toccato, revisore non richiesto.

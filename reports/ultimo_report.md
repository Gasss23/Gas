# Ultimo report — 2026-12-27 — «resa dei testi» del CRM e #558 mergiata (chat CRM)

## DECISIONI UMANE RICHIESTE

1. **Merge di questa PR** (resa dei testi): dopo il viaggio dell'operatore («il resto lo facciamo domani», 27-12).
2. **Prova sul numero dell'operatore** (`invio-prova` a invio spento: apre WhatsApp sul Mac col testo, non manda niente): quando l'operatore è al Mac.
3. **Dati per il CRM** (servizi; clienti col telefono, servizio, capitale e risultato del mese): il CRM del Mac è vuoto.
4. **Controllo dell'esperto** sulla frase del testo 3, **backup delle chat di WhatsApp**, **`--attendi` sì o no**, **idea 2** (lista preparata da sola con avviso su Telegram) sì o no, **cifre CPA** di Equiti e TMGM.

## Esito

- **#558 mergiata** (8d0f7764) col «mergia se verde» dell'operatore (27-12): `unit-suite` e `handoff-check` success, `verifica-bot` neutral (tocca CLAUDE.md), nessun conflitto, token non admin. Prima del merge main era cambiato tre volte (#542 e #555, #544, #556 di altre chat): tre merge di main nel ramo, conflitti solo nei report, review di merge #1104-#1106-CRM: `FATTA`.
- **Resa dei testi** (decisione 44, idea accettata dall'operatore il 26-12: «ci può stare»): nuovo modulo `modules/crm/resa.py` e comando `python -m modules.crm testi-resa`. Per ogni testo: messaggi davvero partiti, sì, no, silenzi, in attesa e superati; percentuale di sì su risposte e silenzi quando gli esiti sono almeno 10. I testi riscritti o corretti (a mano o da Opus) vanno in una riga a parte. Nell'uscita solo nomi dei testi e conteggi, nessun dato di cliente. Sola lettura, zero token: `FATTA`.
- **Note del bot sulla #558 su cbe3b873** (pullrequestreview-6518678143): V-1 BASSA (prossimo passo 8 dello stato diceva «accettazione del rischio non ancora data»): corretta; V-2 COSMETICA (date ferme al 26-12): corretta: `FATTA`.
- **Mac**: nessun pull (la #558 è solo documenti; la resa arriva sul Mac dopo il merge di questa PR). Il Mac è a f02bf36f (pull di un'altra chat il 27-12 alle 00:32 UTC): `FATTA` (solo lettura del reflog).

## Test

- CRM: 328 passati (321 → 328, 7 nuovi sulla resa), anche sulla base nuova dopo il merge della #558.
- Kernel e altre suite: nessun file toccato; li rifà la CI.

## Review

- #1101-CRM, #1102-CRM, #1103-CRM APPROVATO CON RISERVE (verdetti integrali nell'handoff). Corrette R-1101CRM-1/2/3 BASSE, R-1102CRM-1 BASSA e gran parte delle COSMETICHE. Resta R-1103CRM-1 COSMETICA: mutanti vivi sull'ordine delle righe e sul nome del testo 2; `NOMI_TESTI` segue da solo una versione nuova dei testi; se la lettura fallisce a DB aperto esce «Nessun messaggio inviato», come negli altri comandi di lettura.
- Il diff della resa portato sulla base nuova è identico byte per byte a quello revisionato in #1103-CRM (stesso sha256 del diff staged): i file toccati non sono cambiati su main.

## Limiti dichiarati

- V-1 BASSA della #557 (prima riga dello script di Invio fuori dal blocco degli errori «sicuri») resta aperta: direzione sicura, da correggere alla prossima fetta sull'invio.

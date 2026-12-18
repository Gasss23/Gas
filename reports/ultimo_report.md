# Ultimo report — 2026-12-18 — firma su tutto il compito in coda (secondo passaggio di M1 sulla #514), con il punto 2 del secondo passaggio di M1 sulla #515

## DECISIONI UMANE RICHIESTE

1. Merge della PR #515 (ramo `claude/sottofondo-coda-firma`) secondo CLAUDE.md §10: secondo passaggio di M1 fatto (nessuna alta); M1 la mergia quando bot e verifica esterna sulla testa nuova non hanno riserve medie.
2. Dopo il merge, sul Mac: `git pull` in `~/Gas` e SUBITO il riavvio del bot Telegram e del server voce (un processo vecchio ancora acceso scrive compiti senza firma, che il codice nuovo rifiuta; vedi «Limiti»).

## Esito

- **(1) di M1, la firma copre voce, stato e creato**: `FATTA` — ogni file di compito porta la firma del kernel sui campi id, compito, voce, contaminato, stato e creato, rifatta a ogni scrittura da un punto unico; un compito senza firma valida (scritto da fuori, alterato, con un id diverso dal suo file) NON parte: diventa «ko» con un avviso. In più un registro dei compiti già partiti: una copia intera di un compito già eseguito, rimessa in fila, non riparte.
- **(2) di M1, un solo controllo**: `FATTA` — `motivo_coda_ferma` (forte acceso, tetto di oggi, notifiche) usato dal kernel e dall'avvio del computer.
- **(3) di M1, default prudenti**: `FATTA` — senza il controllo del chiamante la coda non parte.
- **(4) di M1**: `FATTA` — `.gas_sottofondo` anche nella lista negata del kernel (difesa in profondità: la lettura era già negata dal cancello).
- **Bot #514 V-1 e V-3**: `FATTA` — un avviso solo per i compiti in coda chiusi perché non validi; titoli di /coda solo con chat privata detta da Telegram.
- **Riserve del revisore (#1036)**: `FATTA` — scrittura sempre sul file letto (un id manomesso non fa riscrivere il compito di un altro), test della ripresa, rifiuto immediato se la firma è impossibile.

- **Punto (2) del secondo passaggio di M1 sulla #515**: `FATTA` — un registro dei compiti già partiti illeggibile (byte non UTF-8, disco rovinato, permessi) non fa partire niente dalla coda, che va in pausa, e l'operatore riceve un avviso; la registrazione lavora sui byte e non ripara il file in silenzio. Gli altri punti di M1 (basse e cosmetiche) sono nello stato, per sua decisione.

Review: #1036, #1037 e #1038-515 APPROVATO CON RISERVE (aperte solo basse e cosmetiche, nello stato).

Test: kernel 1438 PASS, 0 FAIL; sottofondo + Telegram voce + cancello + notte 1699 passed (dopo il riallineamento su main con la #514); dopo la correzione del registro sottofondo 354 passed, Telegram voce + notte + cancello 1346 passed.

Riallineamento: ramo impilato sulla #514, rifatto sopra main 4dbcacca dopo il suo merge.

## Limiti dichiarati

- Compiti in volo al momento dell'aggiornamento: quelli senza firma (scritti dal codice di prima) non partono più e si chiudono con un avviso; per questo dopo il `git pull` vanno riavviati subito bot e server voce (R-1036-5).
- Il registro dei compiti già partiti chiude il replay dalla fila, non dalla ripresa (R-1037-3); un registro illeggibile ferma la coda con un avviso a ogni messaggio dell'operatore, che consuma il tetto giornaliero delle notifiche finché il file non è sistemato (R-1038-515-1).
- Chi scrive nella cartella della coda con lo stesso utente dell'operatore può leggere la chiave e firmare (R-1034-4): la firma protegge da file estranei o alterati.

## Anomalie

- Nessuna.

# Ultimo report — 2026-12-18 — Firme a voce: riserve basse della #497

## DECISIONI UMANE RICHIESTE

1. Merge della PR della fetta (ramo `claude/voce-firme-basse3`) secondo CLAUDE.md §10.
2. Dopo il merge, sul Mac: `git pull` in `~/Gas` e riavvio del bot Telegram.

## Esito

- **Filtro del testo detto (bot #497 V-2 su 3d1eefb4, verifica esterna #497 V-1/V-2, riserva IPv6 del #1001-VOCE)**: `FATTA` — ai bottoni anche «host:porta», IPv6, IP con spazi attorno ai punti e IP a tre numeri (quindi anche «1.000.000», lato sicuro). Limiti dichiarati nel commento e nel design §4g: «127.1», IP a un solo numero, «esempio. it», «esempio .it», «localhost : 8080» (la voce li dice come sono scritti).
- **Domanda «sì» dell'annullo/merge a voce**: `FATTA` — anche una foto, uno sticker o un vocale non capito (dell'operatore, inoltrati o di un altro membro) la fanno cadere, come un messaggio scritto (decisione del 29/11). Un messaggio modificato senza testo no (R-1015V-1, dichiarata).
- **Commenti, testo dell'offerta e docstring di `_firma_a_voce` (bot #497 V-1 su bdace514)**: `FATTA` — dicono che un inoltro, anche dell'operatore, non chiude la firma.
- **Ramo morto `not comandi_ok` (bot #497 V-3)**: `FATTA`.
- **Righe vuote nei test (bot #497 V-2 su bdace514)**: `FATTA`.
- **Motivo «firma di un altro membro» dato prima della classificazione (bot #497 V-3, COSMETICA)**: `SALTATA — comportamento corretto (la firma resta aperta per chi l'ha chiesta), solo ordine del codice`.
- **Righe lunghe del design §4g (bot #497 V-3 su 1064ba32, COSMETICA)**: `SALTATA — stile del documento, nessun effetto`.

Review: #1015-VOCE e #1016-VOCE APPROVATO CON RISERVE; resta R-1015V-1 BASSA.

Test: `tests/test_unit_telegram_voce.py` 179 passed, 0 failed.

## Riallineamento a main (18-12)

Merge di origin/main 37ed8587 (#499 e #501) nel ramo, commit f13ff5e1: nessun file di codice toccato da entrambi i lati; stato con la regola 3 (#499 e #501 tra le mergiate, una riga di riserve BASSE per #499+#501 e una per la #502 con secondo passaggio di M1, bot e verifica esterna #502; «Da fare sul Mac» aggiornato con `clients/voice/` e l'ordine dei riavvii). Review #1017-VOCE-merge APPROVATO CON RISERVE (R-1017VM-1/2 BASSE, R-1017VM-3 COSMETICA; la 2 è chiusa qui). Telegram voce + server voce: 488 passed, 0 failed (revisore).

## Anomalie

Nessuna.

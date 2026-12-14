# Ultimo report — `gas_regole.md` nel backup cifrato (11 dicembre 2026)

Sotto-chat di M1, ramo `claude/backup-gas-regole` da main d9816b6a, PR #470. Compito: chiudere R-948R6M-2 (decisione di M1 dell'11-12: «sì, `gas_regole.md` va nel backup cifrato»). È una fetta di sicurezza, quindi M1 fa il secondo passaggio.

## DECISIONI UMANE RICHIESTE

1. Merge della PR #470: lo fa M1, dopo il secondo passaggio di sicurezza.

## Esito per fetta

1. **Regole nel backup cifrato** — FATTA (55c08804).
   - `gas_regole.md` è entrato in `FILE_SALVATI` ed è facoltativo (`FILE_FACOLTATIVI`): se manca non compare in «mancavano».
   - Se il file non si legge, si toglie la copia a metà, il messaggio dice «gas_regole.md non leggibile» e il resto del backup prosegue.
   - Il ripristino è quello degli altri file: cartella nuova, permessi 0600, collegamenti rifiutati.
   - Guida `reports/setup_backup_cifrato.md` aggiornata con un comando `cp` facoltativo.
2. **Backup in chiaro (`gas backup`)** — NON toccato, ed è voluto. Il backup in chiaro salva solo il database della memoria; i file (`.env`, cronologia, regole) stanno solo nell'immagine cifrata.

## Test

- `tests/test_unit_backup_cifrato.py`: 63 passed. I 4 test nuovi provano:
  - salvataggio e ripristino;
  - file assente;
  - collegamento rifiutato;
  - file illeggibile, con copia a metà tolta.
- Mutanti, tutti uccisi:
  - file tolto da `FILE_SALVATI`: 2 FAIL;
  - niente salto dei facoltativi: 2 FAIL;
  - niente try: 1 FAIL;
  - niente `dest.unlink()`: 1 FAIL.
- Review:
  - #958-R4 e #959-R4: APPROVATO CON RISERVE. Le riserve R-958R4-1 e R-959R4-1 sono chiuse prima del commit.
  - #960-R4: APPROVATO.

## Verifica esterna e correzione

- Verifica esterna su 43d7010d: APPROVATO CON RISERVE (https://github.com/Gasss23/Gas/pull/470#issuecomment-7626902198).
  - V-1 BASSA, chiusa in f5f72c9e (review #961-R4 APPROVATO): con memoria, `.env` e cronologia assenti, le sole regole facevano un'immagine con esito OK. Ora il caso dà «nessun file da salvare», come prima della #470. Test `test_solo_regole_fisse_non_fanno_un_backup`, suite 64 passed, mutante ucciso.
  - V-2 e V-3 COSMETICHE: la docstring di `backup_cifrato_cmd` non cita le regole; un errore di lettura delle regole si vede solo nel messaggio. Restano aperte, nel §7 dell'handoff.

## Secondo passaggio di sicurezza di M1

- OK con 4 BASSE.
- La 2 è chiusa in 08dcd267 (review #962-R4: APPROVATO CON RISERVE, solo due cosmetiche). La chmod a 0600 del file facoltativo stava fuori dal try: se falliva, si perdeva tutto il backup. Ora copia e chmod passano da `_copia_facoltativo`. Test `test_regole_fisse_chmod_fallita_non_fa_perdere_il_resto`; suite 65 passed, mutanti uccisi.
- Le altre 3 BASSE (S470-1, S470-3, S470-4) e le cosmetiche R-962R4-1 e R-962R4-2 sono nelle riserve di `reports/stato_progetto.md`.

## Riallineamento a main

- Merge di main 9fa54d9e (#465, #467) l'11-12: conflitti solo in memoria e log di sessione (regola 3).
- Review #963-R4-merge: APPROVATO CON RISERVE. Kernel sull'indice 1353 PASS, 0 FAIL; backup 65 passed.
- Riserve R-963R4M-1 (verdetti del bot su #465 e #467) e R-963R4M-2 (#467 in «Da fare sul Mac») portate nello stato in questo fine task.
- Terza verifica esterna su bbdd529e: APPROVATO CON RISERVE (https://github.com/Gasss23/Gas/pull/470#issuecomment-7627170832). La V-1 MEDIA (PR in conflitto con main) è chiusa da questo merge; le altre (S470-1, S470-3, S470-4, docstring) erano già dichiarate.

- Merge di main 6486c86c (#466 CRM) il 12-12: conflitti in memoria, log di sessione e stato (regola 3). Review #971-R4-merge: APPROVATO CON RISERVE, solo sullo stato; kernel 1353 PASS, 0 FAIL; backup 65 e CRM 241 passed. Per R-971R4M-1 le righe dello stato su #466 sono quelle della PR #471 (chat CRM), così le due PR non si contendono le stesse righe; per R-971R4M-2 #471 e #472 sono tra le aperte.

- Bot su abc750ad: APPROVATO CON RISERVE. V-1 BASSA: la guida del ripristino sullo stesso Mac diceva di copiare «i tre file»; ora dice anche `gas_regole.md`. V-2 COSMETICA (docstring di `backup_cifrato_cmd`): portata nello stato.

- Merge di main 8a107ed3 (#474 bot Telegram, #473 prompt del bot) il 14-12. Conflitti in memoria, stato e log di sessione (regola 3). Review #975-R4-merge: APPROVATO CON RISERVE. Kernel 1353 PASS, 0 FAIL; backup, voce Telegram e bot 1022 passed. R-975R4M-1 (verdetti finali della #474 mancanti nello stato) e R-975R4M-2 (guida che elencava ancora tre file in due punti) sono chiuse in questo fine task.

## Anomalie

- Nessuna. `hdiutil` vero e il Portachiavi non sono provati: servono il Mac, e qui i test usano un `_Mac` finto.

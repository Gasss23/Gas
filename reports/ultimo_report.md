# Ultimo report — R4: riserve del backup cifrato dopo la #470 (15 dicembre 2026)

Sotto-chat di M1, ramo `claude/backup-riserve-s470` da main 79d2d668, PR #477. Compito (M1, 15-12): «la prossima voce utile della tua area, senza decisioni dell'operatore». Ho scelto le riserve aperte del backup cifrato rimaste dopo la #470: S470-3, S470-4, R-962R4-1 e R-962R4-2.

## DECISIONI UMANE RICHIESTE

1. Merge della PR #477: lo fa M1 secondo la regola di merge.

## Esito per fetta

1. **S470-4, messaggi separati**: FATTA (33ad88a0). Esempio: «salvati … (mancavano: .env; non salvati perché non leggibili: gas_regole.md)».
2. **S470-3, ripristino delle sole regole**: FATTA. Il ripristino rifiuta un'immagine con le sole regole fisse, come la creazione; i file già copiati si tolgono.
3. **R-962R4-1, regole non tolte**: FATTA.
   - Caso: copia o chmod delle regole fallite, e il file a metà non si riesce a togliere.
   - Ora il backup si ferma con un KO e una riga nel log, invece di mettere nell'immagine regole tagliate a metà. Le copie precedenti restano.
   - Il controllo è chiuso nel dubbio (`_esiste_ancora`).
4. **R-962R4-2, mai un `.db` facoltativo**: FATTA, con un commento e un test.
5. **S470-1, collegamento seguito al salvataggio**: NON fatta. Resta aperta nello stato, come per `.env`.

## Test

- Backup cifrato: main 79d2d668 65 passed → ramo 70 passed. Notte: 279 passed.
- Mutanti uccisi:
  - controllo nel ripristino tolto;
  - messaggio unito;
  - `raise` tolto;
  - `_esiste_ancora` che dà via libera se `lstat` fallisce.
- Review:
  - #982-R4: APPROVATO CON RISERVE (R-982R4-1 e -2 chiuse prima del commit);
  - #983-R4: APPROVATO CON RISERVE, con una COSMETICA sui test (R-983R4-1) che è nello stato.

- Merge di main 36049507 (#478) il 15-12: conflitti in memoria, stato e log di sessione (regola 3). Review #984-R4-merge APPROVATO CON RISERVE. Kernel 1367 PASS, 0 FAIL; backup e voce Telegram 152 passed. Nello stato: le 4 BASSE del secondo passaggio di M1 sulla #477; R-984R4M-1, -2 e -3 (verdetti finali della #478 e della #477, intestazione del «Subito, una volta»), chiuse in questo fine task.

## Anomalie

- Nessuna. Un unlink che fallisce davvero non si riproduce nel container, perché lì si lavora come root: il caso è provato con funzioni finte.

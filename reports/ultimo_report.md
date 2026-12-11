# Report — 2026-12-10 — Backup cifrato: riserve dei due passaggi di sicurezza (PR #462)

## DECISIONI UMANE RICHIESTE

1. Merge della PR #462: revisore APPROVATO CON RISERVE (solo BASSE), serve il sì dell'operatore via M1.
2. Secondo passaggio di sicurezza claude.ai su 9c0e3ce5 (via M1): OK, nessuna ALTA o MEDIA; 3 BASSE tracciate in `reports/stato_progetto.md` per una fetta successiva.

## Esito

Primo giro (3 BASSE del secondo passaggio su #452, più V-1 del bot #452):
- **BASSA 1 — cartelle temporanee rimaste dopo un'uccisione**: FATTA. Pulizia all'avvio di quelle più vecchie di 1 ora; SIGTERM/SIGHUP → `SystemExit` (solo sopra il gestore di serie, `nohup` rispettato).
- **BASSA 2 — provvisorio in iCloud che seguiva i collegamenti**: FATTA. `O_CREAT|O_EXCL|O_NOFOLLOW` 0600 e copia dei byte; tolto se la copia fallisce.
- **BASSA 3 — ripristino fallito a metà**: FATTA. Si toglie solo ciò che la chiamata ha creato; superiori 0700; `dest` dentro Documenti, Scrivania o iCloud Drive rifiutata.

Secondo giro (secondo passaggio claude.ai su cf33e2cd, via M1):
- **MEDIA — la pulizia toglieva ogni `gas-backup-*` della cartella temporanea, anche di altri programmi**: FATTA. Cartelle di lavoro dentro `gettempdir()/gas-lavoro-<uid>` (cartella vera dell'utente, 0700, controllata con lstat); pulizia solo lì e solo sui nomi fatti da mkdtemp. Test dello scenario `gas-backup-mio-progetto/importante.txt`.
- **BASSA — secondo SIGTERM durante la pulizia**: FATTA. Dal primo segnale gli altri si ignorano.
- **BASSA — segnale durante l'attach con immagine già montata**: FATTA. Se il punto risulta montato, prima si stacca e poi si cancella.
- R-953R4-1 (test dei gestori di segnale): chiusa.

Riallineamento a main 28332bce (#460 mergiata, solo documenti; richiesta di M1): FATTA, merge senza file del perimetro, quindi senza review.
Riallineamento a main 5ff8b57e (richiesta di M1, PR in conflitto): FATTA. Merge `8f423493`; lo stato è quello di main con la sola riga «Backup cifrato R4 (#452)» del ramo, con le riserve della #462 (le «PR aperte» le riscrive la #460). Review #962-merge APPROVATO. Kernel sul merge 1304 PASS, 0 FAIL; backup 59 passed.

Controlli:
- Test del backup: 30 → 59 (`59 passed`). Suite kernel sul merge con main: 1280 PASS, 0 FAIL.
- Revisore: #951-R4 BOCCIATO → #952 → #953 → #954-R4 APPROVATO CON RISERVE; merge di main (#447) #955-R4-merge APPROVATO CON RISERVE.
- Verifica esterna su cf33e2cd: APPROVATO CON RISERVE (V-1 conteggio test, corretta; V-2/V-3 BASSE tracciate).
- Bot su cb784fc4: V-1 MEDIA = handoff e report fermi a 2082bc10 (corretta da questo /fine-task, con verdetto #954 integrale e R-954R4-1/2 in stato); V-2 e V-3 BASSE tracciate in `reports/stato_progetto.md` (V-3 anche nella guida).
- Riserve aperte: R-954R4-1/2 (test), R-955-2 (cartella delle copie fuori da iCloud non rifiutata), bot V-2/V-3, verifica esterna V-2/V-3. Tutte BASSE, in `reports/stato_progetto.md`.

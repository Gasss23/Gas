# Report — 2026-12-10 — Backup cifrato: riserve BASSE del secondo passaggio di sicurezza #452

## DECISIONI UMANE RICHIESTE

1. Merge della PR #462 (riserve del revisore BASSE: serve il sì dell'operatore, via M1).
2. Fetta di sicurezza: secondo passaggio indipendente nella chat claude.ai col link della PR #462.

## Esito

- **BASSA 1 — cartelle temporanee rimaste dopo un'uccisione**: FATTA. All'avvio di backup e ripristino si tolgono le `gas-backup-*` / `gas-ripristino-*` più vecchie di 1 ora (mai collegamenti, mai di altri utenti, mai con un'immagine ancora montata). SIGTERM e SIGHUP durante il lavoro diventano `SystemExit` (solo sopra il gestore di serie, così `nohup` resta rispettato) e i `finally` puliscono.
- **BASSA 2 — provvisorio in iCloud che seguiva i collegamenti**: FATTA. `os.open(O_WRONLY|O_CREAT|O_EXCL|O_NOFOLLOW, 0o600)` e copia dei byte; tolto se la copia fallisce.
- **BASSA 3 — ripristino fallito a metà**: FATTA. Si toglie solo ciò che la chiamata ha creato (`dest` con mkdir esclusiva; superiori 0700 create una alla volta e tolte solo con rmdir). `dest` dentro Documenti, Scrivania o iCloud Drive rifiutata (V-1 del bot #452), con collegamenti risolti, senza badare alle maiuscole e confrontando st_dev/st_ino.
- Test: `tests/test_unit_backup_cifrato.py` 52 passed (22 nuovi, scritti prima del codice; erano 30); suite kernel 1271 PASS, 0 FAIL.
- Revisore: #951-R4 BOCCIATO (B-951R4-1 MEDIA: `dest` nata durante l'attach poteva essere riusata) → #952-R4 APPROVATO CON RISERVE → #953-R4 APPROVATO CON RISERVE. Riserva aperta R-953R4-1 BASSA (test), tracciata in `reports/stato_progetto.md`.
- Guida `reports/setup_backup_cifrato.md` aggiornata (rifiuto delle cartelle sincronizzate, pulizia dopo interruzione).
- Verifica esterna (commento sulla PR #462): APPROVATO CON RISERVE, solo BASSE. V-1 (conteggio test nell'handoff) corretta; V-2 (cartella vuota 0700 se il segnale arriva tra una mkdir e la sua registrazione) e V-3 (la pulizia delle temporanee guarda solo l'mtime: un backup fermo oltre un'ora, col Mac in stop, può perdere la sua cartella e fallire) tracciate in `reports/stato_progetto.md`; V-4 = R-953R4-1.

## Anomalie

- La suite kernel `kernel_bk3` è partita sul diff della #952; il delta della #953 tocca solo `modules/backup/cifrato.py` e il suo test (52 passed), non gas.py.
